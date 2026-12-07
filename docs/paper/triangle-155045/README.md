# A two-stage construction for the coefficient 1.55045

Assuming Theorem 1.1 of the unrefereed 481-phase manuscript, every sufficiently large integer $n$ admits at least $\lceil 1.55045 n\rceil$ points of the $n$ by $n$ grid with no three collinear. The four parity types share one finite schedule. Its exact mass is $4961450257192368217/3200000000000000000 = 1.550453205372615067\ldots$. The result uses the ordinary mathematical reduction and integer geometric verification. The Lean development covers earlier results. [Theorem 1.1](../481-phase/sections/01_overview.tex) · [Final input](triangle_input.json) · [Final verification record](triangle_record.json)

## Reproduce the three covers

From the repository root, run these commands with Python, NumPy and Numba, with assertions enabled. All inputs and shared kernels are in this checkout.

~~~sh
python docs/paper/triangle-155045/base_cover.py --threads 6
python docs/paper/triangle-155045/northeast_cover.py --threads 6
python docs/paper/triangle-155045/triangle_cover.py --threads 4
~~~

The first command reconstructs every unresolved parent’s children from the density and clock, recalculates the scores and compares the complete vectors with their recorded SHA-256 hashes. It processes 100,016,588 boxes and uses several GB of memory. For a quick check, add `--samples` to the first command. That option recomputes selected boxes at each level and relies on the recorded extrema and counts for the rest. Both later commands always recompute their entire covers. [Base record](base_record.json) · [Shared clock and integer density](../warped-wavefront/input.json) · [Shared angular kernel](../warped-wavefront/enclose.py)

## Base schedule and northeast increase

For this release, the six base levels were reconstructed from their stored integer score vectors. All 100,016,588 scores matched the recorded hashes, and the child counts, maximum accepted scores and omitted masses agreed at each level. Selected boxes at all six levels were also recomputed from the input tables. The northeast and final triangle checks were rerun from the density and clock. [Base verification record](base_record.json) · [Triangle verification record](triangle_record.json)

Start with the published symmetric 20 by 20 density table and warped square-root clock. Multiply the density by $s=50159/50000$. As in the earlier construction, order open cells of side $10^{-48}$ by the clock at their lower left corners, grouping ties. Each phase has duration 6 and the active cells receive their density divided by 6. The finite-clock allowance and the angular score both scale by $s^2$. Six levels cover the whole square with maximum accepted risk below 0.999999999134 and mass 1.550012665615. The earlier note gives the derivation of the angular kernel and credits the square-root wavefront to radon_spectrist and the earlier density rescaling to conic_weaver. [Earlier proof and attribution](../warped-wavefront/README.md) · [Base verifier](base_cover.py)

Next add 400 to each of the four integer density entries on the northeast square $[0.9,1]^2$, before applying the same scale and density denominator of 10,000. The clock stays fixed. On each macro triangle its square-root terms are concave and its correction is affine. Rounding the vertex values down gives a lower bound of 1.968943 on every changed cell’s clock. A root box whose clock upper bound is smaller inherits the base result. For the remaining boxes the verifier uses the increased density, the four slope charts and the finite-clock allowance. The unresolved counts on grids of side 512, 2,048, 8,192 and 32,768 are 3,056, 28,251, 81 and zero. The total mass at this stage is 1.550413937615. [Northeast verifier](northeast_cover.py)

## Replace the last 36 cells

Index the cells of a 160 by 160 grid from zero. Reserve the 36 cells with $(159-i)+(159-j)<8$ for the second stage. On the complement use the preceding schedule, scaling the densities on (151,158) and (151,159) by 0.934150 and 0.844093 respectively, and doing the same on their transposes. Through each first-stage deadline the cumulative field is bounded pointwise by the northeast construction at the corresponding time. Nonnegative chord integrals therefore inherit its risk bound.

For the second stage the input lists one height per transpose pair. Multiply each listed integer by $(99/100)/1000000$. Subdivide into cells of side $1/M$, $M=10^{24}$, and order them by the sum of the two coordinates of their lower left corner, grouping ties. Process all these phases after the first stage. Duration 6 again keeps the rates at most one. Both meshes align with all 160 by 160 cell edges. One may take the finer mesh as the common spatial partition and give the finer cells their stage’s prescribed clock. Rates on mesh lines are zero.

At a second-stage root, count the entire first-stage field. Along a line with major coordinate $x$ and signed slope $-1<u<1$, ideal arrival time $x+y$ increases with $x$. Earlier second-stage donors are on the incoming half of the line. For the staircase clock, outside a slope interval of width $\eta=10^{-10}$ at the problematic endpoint, the additional length is at most $2/(M\eta)$. Each lower-left coordinate sum differs from the point’s sum by at most $2/M$. With $B$ the maximum density and $e=2B/(M\eta)$, a sufficient risk allowance for the four charts together is $2D(2Be+e^2+\eta B^2)$, where $D=30397/50000$. Transposing the coordinates handles the vertical charts. [Finite-sieve check](../wavefront/replay.py)

The verifier rounds donor heights up to units of $10^{-5}$ for the risk calculation. In each slope interval it expands the donor rectangles in the secondary coordinate by the maximum primary-coordinate separation from the root times the half-width of the interval. For the first stage it maximizes the sum of the resulting piecewise-affine chord projections across the root’s intercept interval. For the second stage it encloses the incoming part of each rectangle. It squares the sum of the two bounds in each chart before integration. It subdivides unresolved boxes into all their children, using transpose symmetry. The mass and capacity checks use the exact input densities. [Triangle verifier](triangle_cover.py)

| Subdivision per 160-grid cell | Slope intervals per chart | Root boxes checked | Unresolved |
|---:|---:|---:|---:|
| 4 | 4,096 | 296 | 296 |
| 8 | 8,192 | 1,168 | 1,168 |
| 16 | 16,384 | 4,640 | 3,579 |
| 32 | 32,768 | 14,275 | 83 |
| 64 | 32,768 | 332 | 0 |

The second-stage risk bound is below 0.999999834, including the staircase allowance. Sweeping vertex intercepts for all primitive directions through height 6 and bounding larger heights $h$ by $B/h$ gives a maximum designated load of at most 1.9924759888. Designate heights through 12 and take $K=1.995$, $\lambda=0.8$ and $\rho=0.05$. The ordinary-line loads are at most $B/13<0.8$. For $r$ the larger of the two stage risk bounds, take $d=(1+r)/2$, $\gamma=(1+d)/2$, $\xi=(1-d)/8$ and $\zeta=(1-d)/4$. These rational choices satisfy the strict parameter conditions. The claimed coefficient is strictly below the exact mass, as required by Theorem 1.1.
