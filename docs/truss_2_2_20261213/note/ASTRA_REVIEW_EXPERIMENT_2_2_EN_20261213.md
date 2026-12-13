# Astra review of GeoEnclosure Experiment 2-2

13 December 2026 · English draft · DIAGNOSTIC_ONLY

**Recommendation — revise before release.** The numerical comparison holds up. The main mathematical correction is to qualify the inverse map in the Summary and §2. Clarify what ledger replay checked, and complete or remove the outstanding checker entry. I found no reason in these checks to change the reported cell counts or repeat the production run.

**Role.** I developed the package, the projective reduction and the classifiers under the author's direction. Part I checks the supplied paper, figure and records. Part II is my self-review of the method and its implementation. It carries no independent-review status. Text in block quotations below is proposed replacement wording. Line numbers refer to the supplied Markdown.

## Part I. Numerical and editorial review

### 1. Numerical checks passed

I read both full truss ledgers at [a1b969a](https://github.com/cotaxxxx/GeoEnclosure/tree/a1b969a03ced50856a919c8c3d4f207f9f4fecf7/package/evidence/acceptance_full), the two mass summaries, the measurements and the [audit comparison records](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/tree/67d8d72ba6a3b899ba4c3a12efdced50ec630bfe/docs/truss_2_2_20261213/chat_checks). I did not rerun the classifiers or reconstruct the six earlier runs from their original solver files.

| Range | Counted by 2-2 | Excluded | Undecided | Both | Only 2-2 | Only 2-1 | Neither | Different k on overlap |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| ① | 3,704 | 0 | 392 | 3,704 | 0 | 156 | 236 | 0 |
| ② | 3,376 | 0 | 720 | 3,234 | 142 | 332 | 388 | 0 |

Each ledger has 4,096 distinct grid addresses. For ①, 1,240 + 2,464 = 3,704 and all 392 undecided cells carry `SIGN`. For ②, 1,420 + 1,900 + 56 = 3,376 and 180 + 540 = 720. With equal areas, the counted, excluded and undecided fractions are 463/512, 0, 49/512 in ① and 211/256, 0, 45/256 in ②.

**Figure 1.** I sampled a 3×3 pixel neighborhood at each cell center in each panel of the supplied WebP. All 4,096 middle-panel labels agreed with the range ② ledger. All 4,096 right-panel categories agreed with the comparison reconstructed from the left and middle panels. The full cross-tabulation is below. U means undecided.

| 2-1 union ↓ / 2-2 → | U | 1 | 2 | 4 | Total |
|---|---:|---:|---:|---:|---:|
| U | 388 | 0 | 110 | 32 | 530 |
| 1 | 192 | 1,420 | 0 | 0 | 1,612 |
| 2 | 140 | 0 | 1,790 | 0 | 1,930 |
| 4 | 0 | 0 | 0 | 24 | 24 |
| Total | 720 | 1,420 | 1,900 | 56 | 4,096 |

This also confirms 110 + 32 = 142 newly classified cells, 24 + 32 = 56 cells with four equilibria, and 320 `SINGULARITY` plus 12 `SIGN` among the 332 cells only 2-1 classified. In each of rows 31 and 32, 18 cells have four equilibria.

### 2. Make the central result easy to read

**Subtitle and Summary, lines 2, 44–46.** The phrase “decides 142 cells that 2-1 left undecided” is correct. Specify range ② and distinguish the gain from the total coverage of either method. Suggested subtitle and Summary sentence, respectively.

> Two methods agree wherever both give a count. In range ②, the projective method classifies 142 additional cells.

> In range ②, Experiment 2-2 alone classified 3,376 cells and the six-run union of 2-1 classified 3,566. Each covered cells the other missed. Together they classified 3,708 of 4,096 cells, reducing the undecided set from 530 to 388.

This is a reduction of 142/530, or 26.8%, in the undecided set when the results are combined. The absolute gain is 142/4,096, or 3.47 percentage points of the whole grid. Neither percentage measures an improvement in standalone coverage.

**Summary, lines 16–22, and §1, line 52.** Introduce x and y where p first appears. Explain the two length bounds and specify which zero-load cells have varying counts.

> A fixed load $P=(P_x,P_y)$ acts at the movable apex $p=(x,y)$. The force is undefined at the two supports, which lie outside the position domain. In range ① both lengths must lie in the closed interval $[4L/5,6L/5]$. In range ② there is no further restriction on position.

> In range ② each of the four closed cells sharing the origin contains loads with three, four and five equilibria. No single count can describe any of those four cells.

**§§1, 4, 8 and 9, lines 54, 97, 102, 153 and 160.** Replace “two independent derivations” with a precise description of the design and prior knowledge. Define the baseline as the union wherever the comparison is introduced. Git timestamps establish commit order. Retain the disclosure of prior knowledge.

> We compared two mathematical formulations implemented in separate programs. The developer of 2-2 knew the published results of 2-1. The classifier read no published counts, maps or candidate positions. Across the cells both methods classified, the counts agreed in all 3,704 cells of ① and all 3,234 cells of ②.

> The headers were committed at 18:44:29 JST (51bfcc7). The classifiers were committed at 18:48:11 JST (27a1f63). The audit comparison script was committed before the results arrived (061ea6e).

**§5, lines 106–115.** “There are exactly five” reads as an unconditional theorem. Also change “Experiment 2-1 cells” to “Experiment 2-2 on the grid of 2-1”. Add a sentence for the third ledger category.

> Both backends returned five planar equilibria throughout $\mu\in[1/10000,1/2]$, with one leaf covering the interval on each backend. The standard-library backend uses rational arithmetic with outward bounds for irrational square roots. No mass interval or load cell was excluded in any of the four ledgers.

**§5, lines 117–119.** The attachment is WebP. The draft links to a sibling PNG. For the supplied pair use `![Figure 1](figure_2_2_en.webp)`. In the repository the PNG is under `figure_2_2/figure_2_2_en.png` relative to the note. Check the actual release layout. Suggested caption follows.

> Figure 1. Range ②. The left panel combines the six published runs of 2-1. The middle panel shows 2-2. In both, grey means undecided. In the right panel, light blue marks equal counts, red marks cells classified only by 2-2, green marks cells classified only by 2-1, and grey marks cells neither classified. No common cell had different counts.

**§6, lines 136–141, and §8, line 153.** “The row of zero vertical load” is a shared edge. “Where several equilibria crowd together” suggests a spatial separation measurement absent from the comparison. Use the measured counts directly.

> Of the 56 cells assigned four equilibria by 2-2, 36 share an edge with $P_y=0$, with 18 on each side. The projective method recovered all 24 four-equilibrium cells of 2-1 and classified 32 more. The comparison does not measure the distances between equilibrium positions.

**§7, lines 145–148.** Replace “the check maker” by “the independent reviewer” or “the developer of the independent ledger checker”, as appropriate. Replace “vanished” and “true equilibria” in the floating-point check with the actual residuals from the [stage 3–4 audit](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/67d8d72ba6a3b899ba4c3a12efdced50ec630bfe/docs/ge_tool_20261213/CHAT_AUDIT_ASTRA_GE_PACKAGE_STAGE3_4_20261213.md).

> The largest observed absolute residual was $2.2\times10^{-11}$ for the identities at 20,000 sampled positions and $5.2\times10^{-12}$ for the chart formulas at 50,000 equilibrium samples. The smallest observed core value of T in 200,000 samples was 0.518. These floating-point checks are diagnostic.

Replace “[Independent ledger checker … to be filled.]” with the actual scope, version, result and record identifier once available. If still pending at release, use the following sentence and make the same status clear under Use of AI.

> Independent verification of the four production ledgers is pending.

**§9, lines 162–166.** “No virtual environment could be made” is broader than the observed failure. The stops occurred during setup, including earlier package checks.

> Three setup issues arose before the production run. The system Python lacked ensurepip, so the initial attempt to create a pip-enabled environment failed. An existing uv environment had no pip. A previous build also left an untracked directory in the work tree. The Judge approved a separate environment in the working folder and moving the build output outside the work tree. None of these stops required a repeat of the production calculation.

**§10, lines 171–176.** Give immutable references and full digests. The internal truss identifiers still say “Experiment 2-1” because they predate the decision to publish this as 2-2.

> The preregistered acceptance cases `r1-full` and `r2-full` retain the original problem name “Experiment 2-1” in their headers. Their results constitute the two truss ledgers for Experiment 2-2. The [run table](https://github.com/cotaxxxx/GeoEnclosure/blob/a1b969a03ced50856a919c8c3d4f207f9f4fecf7/package/evidence/acceptance_full/measurements.csv) gives all four full SHA-256 digests. The [production procedure](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/71ea3f8/docs/ge_tool_20261213/REQUEST_DIG_GE_PACKAGE_ACCEPTANCE_FULL_20261213.md) and [comparison script](https://github.com/cotaxxxx/experimental-mathematics-ai-collaboration/blob/061ea6e/docs/truss_2_2_20261213/chat_checks/compare_2_1.py) document the two separate steps.

## Part II. Self-review of my reduction, classifier and package

### 3. Qualify the inverse map before publication

**Summary, line 24, and §2, lines 72–78.** The sentences “Each root of G corresponds to exactly one equilibrium and back” and “One projective point gives one position” are false without the branch and admissibility conditions. A counterexample is already inside the requested domain. At $P=0$ in range ②, the two positions $(L,0)$ and $(-L,0)$ both solve the force equation. They give $m=L,\ n=\pm1,\ [c:d]=[0:1]$ and $T=0$. Both give the same projective point and satisfy $G=0$. Neither position is a support, since $L>1$.

Even with nonzero T the branch matters. For $b=0$ and $0<a<L-1$, the same point $[0:1]$ has $T=\pm a$. Both branches satisfy $m=L\pm a>1$ and give distinct positions. The classifier already treats the two branches separately. This is a correction to the exposition.

**Suggested Summary replacement**

> We describe each direction by a unit pair $(c,d)$, identifying opposite pairs. This leaves one continuous parameter. For each direction we test the possible signs of an auxiliary quantity T. With $T\ne0$, each admissible root on a specified branch corresponds to one equilibrium, and conversely. If the calculation cannot rule out an admissible solution with $T=0$, it leaves the cell undecided.

**§2, “Back again”.** Show how the inverse follows from the equations. Keep the existing $d=0$ argument. Insert the following after defining m and n.

> For $d\ne0$, the identity $dG=(c-bd)-cT(T+Ld^2)$ gives $c-bd=cmT$. Substituting this into the equation for $T^2$ and dividing by $T^2$ gives $m^2c^2+n^2d^2=1$. Hence $m^2-1=d^2D$ and $1-n^2=c^2D$. With $m>|n|$, the recovered distances are $r=m+n$ and $s=m-n$. Also $bd=c(1-mT)=cd^2(Lm-D)$, which recovers the vertical load. In range ① the length bounds must hold as well. Once the sign of T is fixed, the inverse is unique for an admissible root with $T\ne0$.

**§2, “Charts”.** Qualify “A root is a genuine position exactly when …” and explain how the physical restriction is checked. A reader new to projective coordinates needs the reason for both ratios.

> A chart is a choice of ratio for describing the same direction. Use $z=d/c$ when $|d|\le|c|$ and $t=c/d$ when $|c|\le|d|$. Where the charts meet, $z=t=\pm1$. On the core the two lengths at a root are $(h+a)/T$ and $(h-a)/T$. In ① the length bounds imply $m\le6L/5$ and $|n|\le L/5$. Thus $z^2=(m^2-1)/(1-n^2)\le((6L/5)^2-1)/(1-(L/5)^2)<1$. The core suffices. On the reciprocal chart in ②, a root with $T\ne0$ is admissible exactly when $m=T+L/(1+t^2)>1$.

### 4. Explain the crossing rule and the stopping codes

**§3, steps 2 and 3, lines 84–87.** The derivative identities apply only at zeros. No uniform monotonicity on the entire sector is needed. The endpoint check is at the representative load. A root can move across a sector edge at another load.

> Each sector is one of 256 equal closed subintervals of the chart coordinate. The interval test must give the same strict derivative sign at every possible zero in an active sector. All such zeros are simple. Two consecutive simple zeros would cross in opposite directions, so there can be at most one. At the midpoint load, opposite endpoint signs therefore give one root and equal signs give none. If an endpoint sign at that load is inconclusive, the cell is undecided. A root may cross a sector boundary as the load varies. At a chart seam the coordinate change $t=1/z$ has nonzero derivative. The continuation argument applies to the joined parameter space.

**Summary, §§3, 5 and 6, lines 31–32, 45, 89, 110–113 and 137–141.** Replace “near a support” in both tables with `SINGULARITY`. The code covers failure to separate $T=0$ as well as failure to establish positive lengths. It records no minimum distance to a support. The zero-load example above shows the distinction. Use S for a support to avoid reusing $C=1-a^2-b^2$.

> `SIGN` means that a strict derivative sign at possible roots could not be established. `SINGULARITY` means that the test could not separate a support or exclude a possible zero of T. `BOUNDARY` covers inconclusive length-limit or midpoint endpoint tests. No cell in this run received `BOUNDARY`. Of the 332 cells classified only by 2-1, 320 received `SINGULARITY` and 12 received `SIGN` in 2-2.

> As the apex approaches a support S, limiting loads lie on the circle $\lVert P-(2-L)S\rVert=L$. The force at the support itself is undefined. The term “pseudo-caustic” in 2-1 refers to the corresponding limiting curve in the lens model.

### 5. State the exact scope of verification and timing

**§§5 and 7, lines 115 and 148.** Replace “Every leaf was re-evaluated” with the precise replay scope.

> The checker verified the partition, call budget and summary of each ledger. On the recorded backend it recomputed all recorded interval observations. The two truss ledgers contributed $2\times4096\times6=49,152$ observations, and the two mass ledgers contributed $2\times9=18$. All 49,170 matched exactly. This replay checks the declared observations. It does not repeat the sector classifications or independently derive the counts.

The six truss quantities are $a,b,a^2+b^2,L,F_{\rm core}(-1),F_{\rm core}(1)$. Listing them once would help readers understand the scope.

**Summary table, §8 and §9.3, lines 32, 155 and 161.** Change “Classifier time” to “Run time before observation replay”. The timer surrounds `cover.run`, which includes bisection, writing and internal checks. My initial estimate and the [subsequent estimate](https://github.com/cotaxxxx/GeoEnclosure/blob/e59e5f13070daeb7f2455f343a3d1f5e93272d37/package/STAGE4.md) should both be disclosed.

> Before deriving the scalar method, we estimated 2 h 21 min to 7 h 50 min using assumed slowdowns relative to the earlier C++ workload. After testing 24 cells per range on a different machine, we revised the estimate to about six minutes including replay. On the research PC, the two truss runs took 55.85 s and 120.34 s before replay. Replaying their observations took another 2.39 s in total. The two experiments used different workloads and languages, so we draw no speed comparison.

### 6. Optional additional finding for §6

This is a new post-run geometric check. It should be labeled as such if included. It uses the supplied comparison panel and the 2-2 ledger, without any new equilibrium calculations.

> In range ②, 224 closed cells intersect at least one of the two limiting-load circles. All 224 belong to the 388 cells left undecided by both methods. Of these 224 cells, 220 carried `SINGULARITY` and four carried `SIGN` in 2-2.

For each circle I compared the minimum and maximum squared distances from its center to each closed rectangle with $L^2=26/25$. For the maximum use the corners. For the minimum clamp each center coordinate to its interval. Reflect the horizontal coordinate so the center is $2-L$. At a tested point with $u=2-P_x>0$, the sign of the squared distance minus $L^2$ equals the sign of $(u^2+P_y^2)^2-4u^2(26/25)$. If the horizontal projection lies inside the interval, the minimum uses only the vertical distance. These comparisons use rational arithmetic. A separate 60-digit distance check gave 114 cells per circle with four shared, hence 224 distinct cells. The other 164 cells in the common undecided set do not intersect either circle. This finding alone says nothing about whether a uniform count is possible in each of the 224 cells.

**Scope of my recommendation.** The exceptional case concerns my own reduction. The failure codes and probe list already provide safeguards in the implementation. The draft needs to carry those qualifications into its headline claims. The independent ledger check remains a separate item for the author to report.
