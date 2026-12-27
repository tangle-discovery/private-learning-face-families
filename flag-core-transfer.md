---
kind: claim
evidence_artifacts:
  - artifacts/coatom_faces.py.md
  - artifacts/coatom_graphs.py.md
  - artifacts/coatom_check.py.md
  - artifacts/flag-core-result.json.md
rerun_command: ["python3", "-c", "import pathlib; p=pathlib.Path('artifacts/coatom_check.py.md'); exec(compile(p.read_text().split('```python\\n')[1].split('\\n```')[0],str(p),'exec'))"]
rerun_expect: "COATOM_COMPRESSION_CHECKS_PASS"
---

# The face reduction only needs a thick set of flags

This is a conditional transfer lemma, not a compact-core construction or an R0 improvement. It identifies another possible size reduction: retain a carefully chosen set of flags in a large ambient face lattice and tag only their endpoint coatoms. The exact-secrecy obstruction in tag-entropy.md does not automatically apply to this changed flag distribution and endpoint set.

Let F be a finite inclusion lattice of subsets of U, with bottom empty, top U, all singleton atoms, all maximal chains of rank m+1, and meet/join breadth at most two. Thus every triple meet and triple join reduces to a pair. Take m>=2. Let Gamma be a nonempty set of complete flags

    empty=R_0<R_1<...<R_m<R_(m+1)=U.

A level-j panel fixes every flag entry except R_j, for 1<=j<=m. Suppose every panel meeting Gamma contains at least K flags of Gamma, with K>=(m+1)^4. No uniform panel size, transitivity or uniform distribution on all ambient flags is assumed. Choose the hidden flag uniformly from Gamma.

Let B be the union of its nonempty proper faces, together with U; let P be its endpoint coatoms R_m. Write f=|B|+1 and N=|P|. Define

    kappa=100f, k=10m*kappa^2,
    Q=the least power of two at least f*k.

There is an explicit finite binary class with

    |C|=Q^2*(kappa Q^2)^N,
    VC(C)=2, LD(C)=m+2,
    SC(C)>(m log m)/40 for m>=2^60                  (FC1)

in the reference setting, for every improper randomized learner. The lower bound is for realizable (.1,.1)-PAC learning and replacement (1,n^(-1.1))-DP on all inputs. Moreover log|C|=Theta(N log f), with absolute constants. All parameter choices and searches are finite; no efficiency claim is made.

## Selected endpoints still separate every cover of a selected flag

Fix a flag R in Gamma and an index j, 1<=j<=m+1. There is a D in P containing R_(j-1) and not containing R_j. If j=m+1, use D=R_m. Otherwise successively change the entries at ranks j,j+1,...,m, always staying inside Gamma, and always choose a value different from the corresponding original R_t. This is possible because the current occupied panel has at least two choices.

At the first change, the new R'_j and R_j are distinct rank-j faces between R_(j-1) and R_(j+1). Their join is R_(j+1): it strictly contains each and is bounded above by that rank-(j+1) face. Inductively suppose join(R_j,R'_(t-1))=R_t. The next R'_t contains R'_(t-1), is contained in R_(t+1), and differs from R_t. It cannot contain R_j, since then it would contain their join R_t and equal R_t by rank. Hence join(R_j,R'_t)=R_(t+1). All changed faces still contain R_(j-1). At the last step D=R'_m is the endpoint of a flag in Gamma and has the required separation property.

For j=2,...,m+1 choose such D_j. They are distinct: if i<j, D_j contains R_(j-1) and hence R_i, while D_i does not contain R_i. In addition D_j is hidden at every R_i with i<j, and becomes visible at R_j and every later face. This is the witness sequence needed for the exact Littlestone lower bound; full coatom generation of the ambient lattice is unnecessary.

## The class and its dimensions

Use the coatom-only construction of [coatom-compression.md](coatom-compression.md), with tags only for D in P and query sheets only for B in B. Each target has independent parameters x_D in a fixed kappa-element subset of F_Q, affine adjustments A_D, and an affine reference T. Set

    c_D=sum_(E in P, E disjoint from D) x_E,
    f_B=T+sum_(D in P, B subset D) c_D A_D.

At sheet B the visible word w_B lists the tags (x_D,A_D) for D not containing B. Give every query sheet a disjoint set of k horizontal coordinates. Label (B,w,a,b) by one exactly when w=w_B and b=f_B(a); include a zero-labeled dummy input. The reference sheet U displays every tag and its line is T. It therefore distinguishes all parameter assignments, proving the cardinality in (FC1). Since N<=f and f>=m+2, the least-field choice gives log Q=Theta(log f) and log|C|=Theta(N log f).

The VC upper bound from coatom-compression.md still applies. The join C of a chosen pair of three bases need not be a query sheet: its formal list and line are defined by the same formulas. The pair's lists determine the list there, and its two distinct horizontal coordinates determine that affine line. This determines the third label. Thus VC<=2. Two reference-sheet evaluations shatter two points.

The join-maintenance online learner of [proof.md](proof.md) still makes at most m+2 mistakes: its joins are taken in the ambient lattice, even if the current join is not a queried face. For the matching tree use any selected flag and the D_2,...,D_(m+1) proved above. Set all adjustments to zero. Two queries at R_1 can independently fix T's two heights. At R_j, key D_j becomes visible for the first time. Query its baseline value and choose the actual key equal to or different from it; previous witness keys are already fixed and later ones stay hidden. These m further levels realize every branch. This proves LD=m+2.

## The improper reference lower bound

A word-task record is dummy with probability 1/2 and otherwise a uniformly chosen R_j, j in [m]. Conditional on the hidden flag these records are independent. Success is outputting a point of R_m. Independently draw a uniform tagged target. Apply the missing-bit sampling transformation of proof.md: at a uniform sheet coordinate, set the last bit of the true height to one and use its original last bit as the label. This is realizable. Coupled recordwise preprocessing, independent of the flag, preserves replacement privacy on every pair of size-n inputs.

Write I=R_m. Test endpoint candidates D in P by varying their key, with one row for every queried sheet. For I, the original key is uniform conditional on the sample, learner output and other target parameters: all training bases lie inside I, so neither their lists nor their lines use x_I. The whole table, without identifying its original key, is fixed. At most f-1 rows select keys, so I is discarded with probability less than 1/100.

For D disjoint from I, condition on all keys, all adjustments except A_I, and T+c_I A_I. The adjustment A_I remains uniform affine. Every incorrect trial key shifts the line on each hidden row by a nonzero scalar times A_I plus a fixed line; the trial list and predictor are fixed. For each pair of distinct coordinates, the two affine evaluations are independent uniform field elements. Conditional on that pair's displayed heights, their two missing bits are independent uniform bits. Hence the correctness indicators are pairwise independent, the score has mean 1/2 and variance 1/(4k), and its chance of reaching 4/5 is less than 3/k. There are at most N*kappa*m such cells, giving total failure less than 3/1000. This does not condition on all k displayed heights at once.

PAC accuracy ensures some hidden row has original-key score at least 4/5. Thus with probability at least 887/1000, I survives and no surviving endpoint is disjoint from I. The Helly decoder of proof.md works on this endpoint subfamily: the survivors intersecting every survivor include I, have a nonempty total intersection, and that intersection lies in I. A total deterministic fallback handles failed runs. The word-task success is therefore at least 17/20, including for improper randomized learner outputs.

Erase the records at level j by replacing them with dummy records. Conditional on every other flag entry, the remaining database is independent of R_j, and R_j is uniform among the flags of its occupied panel in Gamma. Distinct middle faces in a two-rank interval intersect exactly in R_(j-1), because they are distinct covers of that face in an inclusion lattice. A fixed point can consequently belong to at most one of their differences from R_(j-1). Its probability of first appearing at level j after erasure is at most 1/K.

The first-appearance events partition R_m. If T_j is the number of erased records, then T_j is Bin(n,1/(2m)), independently of the flag. Applying replacement group privacy to each fixed event and then averaging gives exactly

    17/20 <= m*mu/K + m*delta*(mu-1)/(e-1),
    mu=(1+(e-1)/(2m))^n.                            (FC2)

Only the inequality K>=(m+1)^4 was used in the explicit arithmetic in proof.md. That calculation yields n>m/4 and then n>(m log m)/40 for m>=2^60 with delta=n^(-1.1). This proves (FC1). No exponentially small-delta, proper-output or computational assumption has entered the transfer.

## What would improve the rung

If M=|Gamma|, then N<=M and f<=mM+2. Thus an ambient-lattice flag core with the hypotheses above and M<=2^(m^O(1)) would give R1; M<=2^(O(m polylog m)) would give R2. The panel condition implies N>=K, so size tends to infinity, while VC stays two. These are conditional implications, not constructed cores. The reference lower bound is m log m and log log|C|=O(log M+log m), which proves the stated rung arithmetic whenever such cores exist.

Choosing every flag gives back the current tower family. In that family, requiring the entire original panel size may force an entire gallery-connected component; this lemma permits a smaller K than the ambient thickness. It supplies no bound on the smallest such core and does not exclude the possibility that the required core is still enormous. None of S1, S2, S3, R0, R1 or R2 has been proved here.

The existing finite [face program](artifacts/coatom_faces.py.md), [independent graph program](artifacts/coatom_graphs.py.md) and [combined replay](artifacts/coatom_check.py.md) certify the square and binary-lift full-flag examples used in coatom-compression.md. They check the ambient cover and separation properties, not the existence of a compact large-K core. The new transfer is the written all-parameter argument above; no new asymptotic assertion is established by computation. From the repository root, this JSON argv reruns those finite supplements:

```json
["python3", "-c", "import pathlib; p=pathlib.Path('artifacts/coatom_check.py.md'); exec(compile(p.read_text().split('```python\\n')[1].split('\\n```')[0],str(p),'exec'))"]
```

Expected stdout includes COATOM_COMPRESSION_CHECKS_PASS. The [replayed finite output](artifacts/flag-core-result.json.md) is preserved; it certifies these existing finite examples, not a compact large-K core.
