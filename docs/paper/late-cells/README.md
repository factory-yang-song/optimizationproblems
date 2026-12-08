# A density change on 83 late cells for the coefficient 1.55163

Assuming Theorem 1.1 of the unrefereed 481-phase manuscript, every sufficiently large integer $n$ admits at least $\lceil 1.55163 n\rceil$ points of the $n$ by $n$ grid with no three collinear. The schedule is the base schedule of the two-stage construction with its density changed on 83 cells in rows and columns 10 to 19 of its 20 by 20 table, the cells its clock reaches last. The change takes the place of that construction’s northeast increase, and there is no second stage. Roots that the change cannot affect inherit that construction’s recorded base cover. The four parity types share one finite schedule. Its exact mass is $310326058673/200000000000 = 1.551630293365$. [Theorem 1.1](../481-phase/sections/01_overview.tex) · [Two-stage construction](../triangle-155045/README.md) · [Verifier](late_cover.py)

Everything except the change on these 83 cells is the work of [`agolkjaoi/no-three-in-line-lean` at `da6e096`](https://github.com/agolkjaoi/no-three-in-line-lean/tree/da6e096827279219443ab771e2ad5797cf796a08), of which this branch is a copy with this folder added: the density table, the clock, the scale, the angular kernel, the recorded base cover and the northeast verifier that `late_cover.py` copies. The change, the verifier copy, its replays and this note were prepared by an AI agent (Factory Droid) directed by the account holder. The result is unrefereed, and no independent outside verification is claimed.

## Reproduce the cover

From the repository root, run this command with Python, NumPy and Numba, with assertions enabled. All inputs and shared kernels are in this checkout.

~~~sh
python docs/paper/late-cells/late_cover.py --threads 6
~~~

The command recomputes the whole cover described below from the density and clock. It checks the mass and the number of boxes tested and left unresolved at each level against the values written in the script, and it checks that no accepted risk bound exceeds the largest one in the base record. It reads the recorded base cover and does not recompute it; the two-stage README gives the command that does. Two runs on 8 December 2026 with Python 3.10.22, NumPy 2.2.6 and Numba 0.65.0, made at the same time with 4 threads each, printed identical output, each in about 6 hours 20 minutes. Before them, the same code was run once with 6 threads, in about 4 hours, with its two expected-value checks (the box counts and the equality of the largest accepted risk bound with the base record’s) replaced by recorders, to obtain the box counts. The two runs reproduce every count and every largest bound of that run. [Base record](../triangle-155045/base_record.json) · [Shared clock and integer density](../warped-wavefront/input.json) · [Shared angular kernel](../warped-wavefront/enclose.py)

## The change

Start, as the two-stage construction does, with the published symmetric 20 by 20 density table and warped square-root clock, and with the scale $s=50159/50000$. Index the cells from zero, so that cell $(i,j)$ is $[i/20,(i+1)/20]\times[j/20,(j+1)/20]$. Before applying the scale and the density denominator of 10,000, change 45 integer entries with $10\le i\le j\le 19$, and their transposes, as follows.

| Entry $(i,j)$ | Published | Change | New |
|---|---:|---:|---:|
| (10,16) | 6,875 | +679 | 7,554 |
| (10,17) | 10,091 | −314 | 9,777 |
| (10,18) | 17,070 | −472 | 16,598 |
| (10,19) | 20,329 | +520 | 20,849 |
| (11,14) | 7,273 | +268 | 7,541 |
| (11,15) | 7,588 | +140 | 7,728 |
| (11,16) | 6,071 | +33 | 6,104 |
| (11,17) | 9,130 | +445 | 9,575 |
| (11,18) | 16,315 | −547 | 15,768 |
| (11,19) | 19,658 | +445 | 20,103 |
| (12,13) | 5,118 | +418 | 5,536 |
| (12,14) | 6,905 | −371 | 6,534 |
| (12,15) | 7,205 | +198 | 7,403 |
| (12,16) | 5,221 | −419 | 4,802 |
| (12,17) | 8,035 | +574 | 8,609 |
| (12,18) | 15,524 | −419 | 15,105 |
| (12,19) | 18,984 | +262 | 19,246 |
| (13,13) | 4,811 | +269 | 5,080 |
| (13,14) | 5,652 | −76 | 5,576 |
| (13,15) | 6,163 | +82 | 6,245 |
| (13,16) | 5,384 | +289 | 5,673 |
| (13,17) | 8,136 | +273 | 8,409 |
| (13,18) | 14,971 | −720 | 14,251 |
| (13,19) | 18,171 | +273 | 18,444 |
| (14,14) | 4,251 | +207 | 4,458 |
| (14,15) | 4,945 | −107 | 4,838 |
| (14,16) | 5,776 | −365 | 5,411 |
| (14,17) | 8,776 | +628 | 9,404 |
| (14,18) | 14,093 | −365 | 13,728 |
| (14,19) | 16,595 | +283 | 16,878 |
| (15,15) | 5,113 | +886 | 5,999 |
| (15,16) | 6,295 | −107 | 6,188 |
| (15,17) | 8,827 | −22 | 8,805 |
| (15,18) | 11,791 | +40 | 11,831 |
| (15,19) | 13,262 | +88 | 13,350 |
| (16,16) | 7,318 | −432 | 6,886 |
| (16,17) | 8,181 | −71 | 8,110 |
| (16,18) | 8,467 | +407 | 8,874 |
| (16,19) | 8,641 | +157 | 8,798 |
| (17,17) | 7,645 | +254 | 7,899 |
| (17,18) | 6,895 | −7 | 6,888 |
| (17,19) | 6,619 | +198 | 6,817 |
| (18,18) | 6,432 | +210 | 6,642 |
| (18,19) | 6,282 | +40 | 6,322 |
| (19,19) | 6,106 | +340 | 6,446 |

The table stays symmetric, and its largest entry, 52,946, is unchanged. The 83 cells gain 6,450 units in total. The northeast increase of the two-stage construction instead adds 400 to each of four entries. The clock, the mesh of side $10^{-48}$ and the phases of duration 6 are those of the base schedule. The mass is $s\,(6180397+6450)/4000000 = 310326058673/200000000000$, against 1.550012665615 for the base schedule and 1.550413937615 with the northeast increase. The 45 changes were chosen by an optimization on a floating-point model of the risk, with an allowance for the overhead of the enclosure at each root. How they were found plays no part in the verification.

## The cover

On each macro triangle the square-root terms of the clock are concave and its correction is affine, so the minimum of the clock over a cell is attained at a vertex. Rounding the vertex values down gives a lower bound of 1.610222 on the clock of every changed cell. The smallest vertex values are at the corners $(0.5,0.8)$ and $(0.8,0.5)$. A root box whose clock upper bound is smaller has no changed cell among its earlier donors, whether the change there is an increase or a decrease. Its risk is the same for both tables, so it inherits the recorded base cover, exactly as in the northeast stage of the two-stage construction. Of the 83 changed cells, 31 are decreased and 52 are increased. The argument does not depend on the sign of a change: the verifier, like the northeast verifier, takes the changed cells from the difference of the two tables. The inheritance leaves 59,179 of the 262,144 root boxes of side $1/512$. For them the verifier uses the changed density, the four slope charts and the finite-clock allowance. It is a copy of the northeast verifier with the same level settings, acceptance threshold and rounding. It differs only in its file paths, in the change itself with two assertions on it (the table is symmetric and differs from the published one on exactly the 83 cells), in the mass and the box counts it expects, and in the text it prints. [Northeast verifier](../triangle-155045/northeast_cover.py)

| Root grid side | Slope intervals per chart | Root boxes checked | Unresolved | Largest bound at this level |
|---:|---:|---:|---:|---:|
| 512 | 2,048 | 59,179 | 59,179 | 1.050011 |
| 2,048 | 4,096 | 946,864 | 648,240 | 1.015858 |
| 8,192 | 8,192 | 10,371,840 | 1,499,654 | 1.003929 |
| 32,768 | 16,384 | 23,994,464 | 0 | 0.999921 |

Each later level checks all 16 children of every box the level before left unresolved. The four levels check 35,372,347 boxes in all. The fifth level of the northeast verifier is not needed. The last column is the largest risk bound over all boxes checked at the level, rounded up. The margin at the last level is thin: the largest bound there is 0.999920958059, which is $7.9\cdot 10^{-5}$ below 1. No accepted box has a bound above the maximum accepted risk of the base cover, which the script asserts. The risk bound of the whole schedule is therefore the base cover’s, below 0.999999999134.

## Line load and parameters

The script recomputes the line loads for the changed table. Sweeping vertex intercepts for all primitive directions through height 6 and bounding each larger height $h$ by $sB/h$ gives a maximum designated load of $1245297493/625000000 = 1.9924759888$. This is $s\cdot 24827/12500$, the value for the published table, attained on the line $x+y=1/2$, which meets no changed cell. The largest density before scaling is unchanged, $B=26473/5000$, so $sB\le 6$ keeps every rate at most one and the ordinary-line loads are at most $sB/13<0.8$. The parameters are those of the two-stage README. Designate heights through 12 and take $K=1.995$, $\lambda=0.8$ and $\rho=0.05$. For $r$ the risk bound above, take $d=(1+r)/2$, $\gamma=(1+d)/2$, $\xi=(1-d)/8$ and $\zeta=(1-d)/4$. These rational choices satisfy the strict parameter conditions. The claimed coefficient is strictly below the exact mass, as required by Theorem 1.1.
