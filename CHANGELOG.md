# Changes

## 2026-12-07 — Two-stage corollary for 1.55045

A rescaled warped wavefront, a northeast density increase and a final 36-cell triangular region give exact mass 4961450257192368217/3200000000000000000. All three geometric covers close. Under Theorem 1.1 of the unrefereed manuscript, this yields at least ceil(1.55045 n) points for every sufficiently large integer n. The release includes the input, proof and reproduction commands. [Two-stage corollary](docs/paper/triangle-155045/README.md)

## 2026-12-06 — Warped-wavefront corollary for 1.54509

The 20 by 20 clock correction and integer angular enclosure give a conditional coefficient of 1.54509 via Theorem 1.1. Every root box passed. [Inputs, cover statistics and replay](docs/paper/warped-wavefront/README.md)

The full public replay regenerated all 31,146,120 root-box scores and matched all four stages. A separate 40 by 40 candidate has exact mass 1.552030375 and checks for eleven local boxes. Its whole-board angular cover remains open. [Candidate, data and local replay](docs/research-notes/warped-density-40/README.md)

## 2026-12-06 — Warped-wavefront corollary for 1.54041

The 10 by 10 clock correction and integer angular enclosure give a conditional coefficient of 1.54041 via Theorem 1.1. Every root box passed. [Inputs, cover statistics and replay](https://github.com/agolkjaoi/no-three-in-line-lean/tree/9216d2c387fd69ca6153afb581c71296827bf54a/docs/paper/warped-wavefront)

## 2026-12-06 — Warped-wavefront corollary for 1.5317

Published an explicit clock correction, rational density and complete angular cover for a schedule of exact mass 1.53170374208. The asymptotic corollary uses the unrefereed manuscript's Theorem 1.1. [Original proof and replay](https://github.com/agolkjaoi/no-three-in-line-lean/tree/c54fee0874246952d5e8cdf326cd8d3d81509f37/docs/paper/warped-wavefront)

## 2026-12-05 — Wavefront corollary for 1.517

A new 40 by 40 density of exact mass 1.517008875 passed an integer angular enclosure covering the entire square. This yields a conditional coefficient of 1.517 from the manuscript's Theorem 1.1. [Certificate, parameters and verification commands](docs/paper/wavefront-1517/README.md)

## 2026-12-05 — Wavefront corollary for 1.51501

Published the two-band density, its transfer to Theorem 1.1 and the geometric replay supporting the unrefereed claim for every sufficiently large grid. [Proof and reproducibility instructions](docs/paper/wavefront/README.md)

## 2026-12-05 — Conditional Lean reduction for the 715-phase parameters

Lean proves convergence of the expected output density for binary schedules under explicit mass, line-capacity and root-deadline bounds. At the published 715-phase mass those hypotheses give `ceil(1.51206 n)` for every sufficiently large `n`. Checking them for the archived 715-phase construction remains open. [Proof and hypotheses](NoThreeLine481/Reduction715.lean) · [Compilation records and remaining work](docs/FORMALIZATION_481.md#expected-output-for-the-715-phase-parameters)

## 2026-12-04 — Rescaled schedule and finite exchange certificates

Published the [1.51206 corollary and exact checker](docs/paper/715-corollary/README.md). Added [three finite configurations above 1.522n](docs/research-notes/finite-exchanges/README.md), their independent move families, and sharp upper certificates for nine specified two-ring unions.

## 2026-12-04 — 715-phase supplement

Published the [1.512 proof supplement](docs/paper/715-phase/README.md), exact finite input, checker sources, full-replay record and [standalone ZIP](docs/paper/releases/no_three_line_15120_proof_supplement_20261204.zip). The supplement uses the analytic reduction in the November 481-phase manuscript.

## 2026-11-13 — Repository entry points

Added a short reverse-rank 205 replay with exact expected output and a byte-for-byte CSV comparison. Updated the English and Japanese READMEs, status page and contribution guide to point to the current Lean theorem and its angular certificate premise.

## 2026-11-11 — 481-phase Lean progress

Added the exact final mass and retention comparison from Section 10 as a Lean theorem with explicit lattice mass and retention hypotheses. The [progress page](docs/FORMALIZATION_481.md) links the checked modules and describes their scope.

Completed the 112-row low-height ordinary-line capacity table in Lean. The 13 additional row checks use integer bounds with kernel evaluation, and the combined theorem covers the full common coarse table.

Formalized the general refinement from fractional exposure phases to binary masks, with exact preservation of duration and terminal exposure.

Combined the five stopping bounds into an eventual output theorem for binary schedules with explicit mass, capacity and root-deadline pair-sum hypotheses.

Proved the exact coarse-table mass and the finite-board mass and line capacity bounds for the terminal field with fine-grid boundary erasure. Connected those bounds to the conditional binary schedule theorem.

Proved that the rank-end pair bound controls refined deadlines, and that strict continuum angular slack absorbs the finite lattice error for all sufficiently large boards.

Instantiated the ranked binary schedule with the archived 481-phase input. Proved that the archived input gives the final target conditional on its per-cell continuum angular bounds. Checked the generated rank literal and all Lean decoder outputs against the archived rank file.

Checked general angular checker lemmas for integer chord slices, the external checker’s coordinate maps, the Farey partition, bin estimates and the exact cell acceptance inequality.

Proved the closed-root-box Farey chord bound from rounded endpoint bounds, including the first bin at zero slope.

## 2026-11-10 — 481-phase computer-assisted proof, English Version 0.2

Added the [481-phase English manuscript and complete verification package](docs/paper/481-phase/), with a [current PDF](docs/paper/481-phase/output/pdf/no_three_in_line_481_en.pdf) and [downloadable ZIP](docs/paper/releases/no_three_line_481_complete_en_20261110.zip). The paper gives an ordinary mathematical, computer-assisted proof of a no-three-in-line set of size at least `ceil(1.501 n)` for every sufficiently large integer `n`. This replaces the conditional numerical application of Version 0.1 with a different, fully checked finite input of mass `1.501114506104296875`.

A fresh build and full finite replay completed in approximately 22.6 minutes: all 481 phases and 242,176 positive type/cells passed, with no missing, duplicate or failing cells. All 481 accepted per-phase CSV files were byte-for-byte identical to the supplied records. The package includes exact-arithmetic checks, capacity checks, checker soundness arguments, execution provenance, sources and data. Its reproduction driver uses a new output directory and accepts no cached phase results.

The English proof now includes the common-stopping mixed-moment argument, protected-line concentration with conditional restart, and the fixed loss budget. The finite execution checks geometric inputs; it does not automatically certify the stochastic proofs. No independent human peer review or complete formal verification is claimed.

The 3,242-module partial Lean snapshot is unchanged, and its final `Target` remains unproved in Lean. See the [paper landing page](docs/paper/README.md) and [reproduction instructions](docs/REPRODUCING.md) for the separate mathematical and formalization scopes.

## 2026-11-10 — English mathematical manuscript, Version 0.1

Added a 31-page English proof draft, its editable LaTeX sources, a small exact-arithmetic ledger and checker, and PDF build/layout records. The exposition develops the process, geometric estimates, concentration arguments and finite checking contract. At this edition, the numerical application remained conditional on complete compatible input verification. The [paper landing page](docs/paper/README.md) distinguishes it from Version 0.2.

The 45 small arithmetic checks pass, including all 15,225 pairwise coprimality checks for the 175 finite-sieve factors. These checks do not replay the full geometric certificate. All PDF pages were visually checked, and the PDF has an empty author field. AI involvement is disclosed in the manuscript.

The audited Lean sources and their proof scope are unchanged. Distribution verification now handles the explicitly identified manuscript PDF as a binary artifact, checks it against its recorded SHA-256, and retains text scanning for other files.

## 2026-11-10 — second public snapshot

The one-phase concentration gap described in the first publication has been supplied at the theorem level. Actual history-dependent cuts now feed the stopped exponential estimate, uniform one-phase power tails, and frozen clock-cause smallness. `FrozenFiveCauseOutput` derives the exact 1.501n output from explicit concrete input conditions.

- Added 94 audited modules: 3,148 → 3,242, with the original 3,148 source files unchanged.
- Low-height capacity rows: 79/112 → 99/112.
- Completed benchmark leaves at phase 15301: still 20/80, with 80/320 symmetry images. Partial family checks do not increase this count.
- Updated the remaining-work list and contribution entry points to the full concrete geometry, schedule, mass and root-deadline pair-budget obligations.
- Preserved the exact target, MIT license, AI-use disclosure and absence of named authors.

At this Lean snapshot, the final target remained unproved. The new statements retained their actual hypotheses; they were not a certification of the complete numerical input. See [STATUS.md](STATUS.md), [the audit delta](evidence/progress-update.json), and [publication validation](evidence/publication-validation.json).

This snapshot is based on the audit at 2026-11-09 15:22:46 UTC (2026-11-10 00:22:46 JST), following the first public edition (`2026-11-10-public-1`).

## 2026-11-10 — Git metadata correction

The publication history was restarted with a GitHub noreply identity for both author and committer. References to earlier Git commits were replaced by edition identifiers. All 3,242 original Lean modules, compilation evidence, MIT licensing and AI-use disclosure remain unchanged. This correction adds no mathematical claims.
