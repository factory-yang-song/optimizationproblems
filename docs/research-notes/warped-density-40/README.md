# A 40 by 40 density candidate

**Scope.** This rational input has mass $12416243/8000000=1.552030375$. Its terminal line capacities and eleven local angular bounds have been checked. The whole-board angular bound needed to apply Theorem 1.1 remains open for this input. A separate two-stage schedule has a complete cover for **1.55045**. [Two-stage corollary](../../paper/triangle-155045/README.md) · [Candidate data](candidate.json)

The candidate uses the arrival clock of the earlier 1.54509 corollary and the same density for all four parity types. The search assigned new densities to the four children of each old cell and allowed the total mass of each old row to change. A numerical search adjusted the density using row weights and bands around the saturated antidiagonal. The integer table uses units of $10^{-4}$. The data identify the shared clock table by its hash. [Earlier warped wavefront](../../paper/warped-wavefront/README.md)

The largest terminal capacity over primitive directions of heights 1 through 6 is $797271/400000=1.9931775$. The maximum density is $28217/5000$, so the usual height tail and rate bounds apply. The checker independently sweeps terminal intercepts. It then checks one reference box and ten boxes selected near high risks in a separate numerical search.

For each box, each of the four charts uses 32,768 slope intervals. For a given slope interval and density cell the checker encloses the range of primary coordinates where a line through the root box could cross that cell. It bisects this range, using outward clock bounds to exclude later donors. It counts the entire remaining interval whenever the clock test is inconclusive at the specified tolerance. Squaring the resulting upper sums and adding the finite-schedule allowance gives a maximum below **0.999290** over the eleven boxes. The computation uses the shared clock geometry and exact integer or rational arithmetic. [Checker](check_boxes.py)

Run from the repository root with NumPy and Numba installed.

```sh
python docs/research-notes/warped-density-40/check_boxes.py --threads 3
```
