"""Replay the 31/20 enclosure with the published integer angular kernel."""
import argparse
from fractions import Fraction
import json
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
PUBLIC = HERE.parent / "warped-wavefront"
sys.path.insert(0, str(PUBLIC))
from enclose import compute
from verify import D_STAR, check_sieve, digest_array, discarded_mass, finite_allowance, terminal_loads


def replay(record, data, threads, samples_only):
    import hashlib
    if not __debug__:
        raise RuntimeError("Assertions must be enabled")
    h, phi = data["heights"], data["clock"]
    assert len(h) == 20 and all(len(row) == 20 for row in h)
    assert len(phi) == 21 and all(len(row) == 21 for row in phi)
    assert all(type(v) is int and 0 <= v < 100000 for row in h for v in row)
    assert all(type(v) is int and abs(v) < 200000 for row in phi for v in row)
    assert h == list(map(list, zip(*h))) and phi == list(map(list, zip(*phi)))
    assert (data["height_denominator"], data["clock_denominator"]) == (10000, 10**6)
    assert record["input_sha256"] == hashlib.sha256(json.dumps([h, phi]).encode()).hexdigest()
    scale = Fraction(record["scale"])
    target = Fraction(31, 20)
    assert Fraction(record["target"]) == target and scale > 0
    check_sieve()
    height = Fraction(max(map(max, h)), 10000)
    mass = Fraction(sum(map(sum, h)), 400*10000)
    assert height == Fraction(data["max_height"]) and mass == Fraction(data["mass"])
    assert scale*height <= 6
    loads = terminal_loads(h)
    assert list(loads.values()) == list(map(Fraction, data["capacities"]))
    assert scale*max(loads.values()) == Fraction(record["maximum_designated_load"])
    assert scale*max(max(loads.values()), height/7) < Fraction("1.995")
    assert scale*height/13 < Fraction(".8")
    assert scale*mass == Fraction(record["scaled_mass"])
    error = finite_allowance(height, phi)
    table, clock = np.array(h, dtype=np.int64), np.array(phi, dtype=np.int64)
    prev = None
    previous_fail = None
    peak = Fraction(0)
    for stage in record["stages"]:
        side, angles, bins, divisions, depth = stage["parameters"]
        assert 20 <= side and 10**48 % side == 0
        if prev is None:
            assert stage["checked"] == side**2
        else:
            factor, rem = divmod(side, prev)
            assert factor >= 1 and rem == 0 and stage["checked"] == fail_count*factor**2
        fail_count = stage["remaining"]
        assert 0 <= fail_count <= stage["checked"]
        if samples_only:
            ids = np.array(stage["sample_ids"], dtype=np.int64)
        elif prev is None:
            ids = np.arange(side**2, dtype=np.int64)
        else:
            origin = (previous_fail//prev*factor)*side + previous_fail%prev*factor
            ids = np.sort(np.concatenate([origin+i*side+j for i in range(factor) for j in range(factor)]))
        assert np.all((0 <= ids) & (ids < side**2))
        scores = compute(table, clock, ids, side, angles, bins, divisions, depth, threads)
        if samples_only:
            assert scores.tolist() == stage["sample_scores"]
        else:
            assert digest_array(ids) == stage["ids_sha256"] and digest_array(scores) == stage["scores_sha256"]
            limit = (1/scale**2-error)*2*angles*10**10/D_STAR
            good = scores <= (limit.numerator-1)//limit.denominator
            previous_fail = ids[~good]
            assert len(previous_fail) == fail_count
            assert (int(scores[good].max()) if np.any(good) else 0) == stage["maximum_accepted"]
            assert scale*discarded_mass(table, side, previous_fail) == Fraction(stage["omitted_mass"])
        assert Fraction(stage["retained"]) == scale*mass-Fraction(stage["omitted_mass"])
        peak = max(peak, scale**2*(error+D_STAR*stage["maximum_accepted"]/(2*angles*10**10)))
        prev = side
        print("checked", len(ids), "boxes on grid", side, flush=True)
    retained = Fraction(record["stages"][-1]["retained"])
    assert fail_count == 0 and retained == scale*mass
    assert 0 <= peak == Fraction(record["peak"]) < 1
    assert retained == Fraction(record["retained"]) > target and record["passed"] is True
    print("sample replay" if samples_only else "full replay", "passed; retained mass", retained, "target", target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threads", type=int, default=6)
    parser.add_argument("--samples", action="store_true", help="only recompute the selected scores from each stage")
    args = parser.parse_args()
    record = json.loads((HERE/"base_record.json").read_text())
    replay(record, json.loads((HERE/record["input"]).read_text()), args.threads, args.samples)
