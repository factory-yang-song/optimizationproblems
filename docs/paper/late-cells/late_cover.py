"""Verify a density change on 83 late cells using the 1.55 cover for all earlier roots."""

import argparse
from fractions import Fraction as F
from hashlib import sha256
import json
from math import isqrt
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
BASE = HERE.parent / "triangle-155045"
PUBLIC = HERE.parent / "warped-wavefront"
sys.path.insert(0, str(PUBLIC))
from enclose import compute, root_levels
from verify import D_STAR, finite_allowance, terminal_loads

# Changes in table units of 1e-4, each applied to (i,j) and to (j,i).
CHANGES = [(10,16,679), (10,17,-314), (10,18,-472), (10,19,520), (11,14,268),
           (11,15,140), (11,16,33), (11,17,445), (11,18,-547), (11,19,445),
           (12,13,418), (12,14,-371), (12,15,198), (12,16,-419), (12,17,574),
           (12,18,-419), (12,19,262), (13,13,269), (13,14,-76), (13,15,82),
           (13,16,289), (13,17,273), (13,18,-720), (13,19,273), (14,14,207),
           (14,15,-107), (14,16,-365), (14,17,628), (14,18,-365), (14,19,283),
           (15,15,886), (15,16,-107), (15,17,-22), (15,18,40), (15,19,88),
           (16,16,-432), (16,17,-71), (16,18,407), (16,19,157), (17,17,254),
           (17,18,-7), (17,19,198), (18,18,210), (18,19,40), (19,19,340)]


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--threads", type=int, default=6)
    args = parser.parse_args()
    record = json.loads((BASE / "base_record.json").read_text())
    source = json.loads((BASE / record["input"]).read_text())
    h0, phi0 = source["heights"], source["clock"]
    assert sha256(json.dumps([h0, phi0]).encode()).hexdigest() == record["input_sha256"]
    assert record["passed"] and record["stages"][-1]["remaining"] == 0
    assert record["input_sha256"] == "94b4853f4e939cd5094488e64ce7610e9054deaf9cf8148e098f293d0bc6c797"
    assert F(record["retained"]) == F(310002533123, 200000000000)
    h, phi = np.array(h0, dtype=np.int64), np.array(phi0, dtype=np.int64)
    s = F(record["scale"])
    assert s == F(50159,50000)
    assert (source["height_denominator"], source["clock_denominator"]) == (10000, 10**6)
    for i, j, delta in CHANGES:
        h[i,j] += delta
        if i != j:
            h[j,i] += delta
    changed = np.argwhere(h != np.asarray(h0))
    assert np.array_equal(h, h.T)
    assert ({(int(i), int(j)) for i,j in changed}
            == {cell for i,j,_ in CHANGES for cell in ((i,j), (j,i))})
    mass = s * F(int(h.sum()), 400 * 10000)
    assert mass == F(310326058673, 200000000000)
    height = F(int(h.max()), 10000)
    cap = s * max(max(terminal_loads(h.tolist()).values()), height/7)
    assert cap < F(1995, 1000) and s*height/13 < F(4, 5) and s*height <= 6
    error = finite_allowance(height, phi0)
    million = 10**6
    # On each macro triangle T is concave. Its minimum is at a vertex.
    roots = [isqrt(i * million**2 // 20) for i in range(21)]
    earliest = min(roots[i+x] + roots[j+y] + phi0[i+x][j+y]
                   for i,j in changed for x in (0,1) for y in (0,1))
    print("earliest changed clock >=", F(earliest, million), "total mass", mass,
          "capacity", cap, flush=True)
    active = None
    peak = F(record["peak"])
    levels = [(512, 2048, 8192, 4096, 2), (2048, 4096, 16384, 12288, 3),
              (8192, 8192, 32768, 32768, 4), (32768, 16384, 65536, 65536, 4),
              (131072, 32768, 131072, 131072, 5)]
    expected = [(59179, 59179), (946864, 648240), (10371840, 1499654), (23994464, 0)]
    for stage, (side, angles, intercepts, times, depth) in enumerate(levels):
        assert 10**48 % side == 0
        if active is None:
            ids = np.arange(side**2, dtype=np.int64)
            up = root_levels(phi, ids, side, million)
            active = ids[up >= earliest]
        else:
            factor = side // previous
            assert previous * factor == side
            origin = active//previous * factor * side + active%previous * factor
            active = np.sort(np.concatenate([origin + i*side+j for i in range(factor)
                                             for j in range(factor)]))
        assert len(active) and np.array_equal(active, np.sort(active%side * side + active//side))
        print("testing", len(active), "boxes at side", side, flush=True)
        scores = compute(h, phi, active, side, angles, intercepts, times, depth, args.threads)
        multiplier = D_STAR / (2 * angles * 10**10)
        limit = (1/s**2-error)/multiplier
        ok = scores <= (limit.numerator-1)//limit.denominator
        if ok.any():
            peak = max(peak, s**2 * (error + multiplier * int(scores[ok].max())))
        print("passed", int(ok.sum()), "unresolved", int((~ok).sum()),
              "stage max", float(s**2 * (error + multiplier * int(scores.max()))),
              flush=True)
        assert (len(active), int((~ok).sum())) == expected[stage]
        active = active[~ok]
        if not len(active):
            assert peak == F(record["peak"]) < 1
            print("Late-cell cover complete. Mass", mass, "peak", peak)
            return
        previous = side
    raise RuntimeError(f"{len(active)} root boxes still unresolved")


if __name__ == "__main__":
    main()
