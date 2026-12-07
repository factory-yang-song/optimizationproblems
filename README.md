# No-three-in-line on the square grid

How many points can you choose from an $n\times n$ integer grid with no three on a straight line? In 1975, Hall, Jackson, Sudbery and Wild constructed sets of size at least $(3/2-o(1))n$. This **unrefereed, AI-assisted manuscript** now claims **at least $\lceil 1.55045n\rceil$ points for every sufficiently large integer $n$**, assuming its analytic reduction (Theorem 1.1). [1975 paper](https://www.sciencedirect.com/science/article/pii/0097316575900436) · [1.55045 proof and replay](docs/paper/triangle-155045/README.md) · [日本語](README_JA.md)

The construction increases the density near the northeast corner and moves 36 cells to a final stage with a different arrival order. The exact mass is 1.550453205372615067… and the angular covers leave zero unresolved boxes. The earlier 1.54509 construction uses a single warped square-root clock. [Two-stage input and verification](docs/paper/triangle-155045/README.md) · [Earlier 1.54509 proof](docs/paper/warped-wavefront/README.md) · [1.517 certificate](docs/paper/wavefront-1517/README.md) · [Lean status](docs/FORMALIZATION_481.md)

**Finite grids above 1.522n.** Three coordinate certificates give 61,104 points for side 40,037, 67,688 for side 44,453 and 73,374 for side 48,149. On each board, a family of disjoint, independently applicable small exchanges also exceeds 1.522n. [English research note, coordinates and verifier](docs/research-notes/finite-exchanges/README.md)

The earlier 715-phase construction gives a separate coefficient of **1.51206** using 60,968 angular bounds. Its ledger covers 242,176 typed cells by symmetry and its rescaled schedule retains 242,172. [Rescaling proof](docs/paper/715-corollary/README.md) · [Supplement ZIP](docs/paper/releases/no_three_line_15120_proof_supplement_20261204.zip) · [Replay record](docs/paper/715-phase/replay_receipt.json)

## The 1.501 manuscript

The [English PDF](docs/paper/481-phase/output/pdf/no_three_in_line_481_en.pdf) proves the analytic reduction used in the supplement and presents the 481-phase construction for `ceil(1.501 * n)`. [Reproduce reverse rank 205](docs/REPRODUCING.md#reproduce-reverse-rank-205) · [481-phase ZIP](docs/paper/releases/no_three_line_481_complete_en_20261110.zip)

The single-phase replay rebuilds the checker and verifies 542 cells on Linux or WSL. It includes the cell with the largest recorded angular upper bound in the 481-phase construction.

The complete finite replay accepted **all 481 phases and 242,176 positive typed cells**. Its 481 accepted CSVs matched the original records byte for byte. The [paper page](docs/paper/README.md) links to the editable manuscript, exact arithmetic checks, full replay and execution records.

## Lean formalization

For schedules with a fixed number of binary phases and bounded total duration, Lean proves that the expected number of points lost to stopping is $o(n)$ if the line-capacity and root-deadline pair-sum bounds hold and the normalized input mass converges. At the 715-phase parameters, convergence to the published mass then gives at least $\lceil 1.51206n\rceil$ points for every sufficiently large $n$. Verifying these hypotheses for the published 715-phase data remains open. [Conditional theorem](NoThreeLine481/Reduction715.lean) · [Exact hypotheses and remaining work](docs/FORMALIZATION_481.md#expected-output-for-the-715-phase-parameters)

`target_of_archived481_cell_certificate` derives the exact `NoThreeLine.Target` from the continuum angular bound for every positive typed cell in the published input. The schedule, mass, line capacities and probability argument are connected in Lean. The angular certificate remains the premise for an unconditional Lean proof. [Conditional theorem](NoThreeLine481/Archived481.lean) · [Lean progress and compilation records](docs/FORMALIZATION_481.md)

The 3,242-module audit covers the original Lean snapshot. Its 15,348-phase construction and coverage counts are documented in [STATUS.md](STATUS.md). The newer 481-phase formalization is in [`NoThreeLine481`](NoThreeLine481/).

## Build or contribute

With Elan, Git and the pinned Lean dependencies available, `lake build NoThreeLine.Target NoThreeLine.AffineBranch` checks two small entry points. See the [Lean setup and build commands](docs/REPRODUCING.md#first-lean-build-on-a-new-machine) for dependencies and larger builds. [Lean reading paths](docs/REPRODUCING.md#lean-reading-paths) list useful proof entry points.

[Contribution guide](CONTRIBUTING.md) · [Research notes](docs/research-notes/README.md) · [Changelog](CHANGELOG.md) · [AI use](AI_USAGE.md) · [MIT license](LICENSE)
