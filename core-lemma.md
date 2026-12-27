---
kind: claim
evidence_artifacts:
  - artifacts/core_checks.py
  - artifacts/core_independent.py
  - artifacts/core_check.py
rerun_command: ["python3","artifacts/core_check.py"]
rerun_expect: "CORE_ALGEBRA_CHECKS_PASS"
review_pdf_sources: [{"url": "https://arxiv.org/pdf/2611.39890v2", "page": 20, "sha256": "bcbfd8b4febe853a5c234ad61f8262e461b19fc311f1aaa8f093f3b767190843"}]
---

# A multiscale substitute for the chamber optimizer

All logarithms below are base two, except ln. This is an unassisted finite combinatorial lemma. It replaces Observation 6.5 in [2611.39890v2](https://arxiv.org/pdf/2611.39890v2#page=20) when a larger bottom list is permitted. It is not a statement about private learning by itself.

Let Omega be a finite set equipped with m>=2 panel partitions and maps x_i:Omega->X_i, 1<=i<=m. A panel in the j-th partition changes x_j injectively and fixes all other coordinates. Every panel has exactly p elements, where p>=2 is an integer. For A nonempty, let P(A) be the total number of panels meeting A, over all m partitions, and let N_i(A)=|x_i(A)|, V(A)=product_i N_i(A), K(A)=max_i N_i(A), and r(A)=|A|/P(A). Suppose N_i(Omega)<=p^W for W>=1.

Set

    J = ceil(100m^2 ln(4W)),     p >= m^(20J).

Then there is a nonempty Gamma subset of Omega such that, writing r=r(Gamma), N_i=N_i(Gamma), K=K(Gamma), and eta=K^(-1/(48m)):

(a) r>=sqrt(p)/m;
(b) every panel meeting Gamma contains at least r elements of Gamma;
(c) for every nonempty B subset of Gamma, if N_i(B)<=eta N_i for some i, then r(B)<=m^(-10)r. Consequently |B|<=m^(-10)|Gamma|.

The construction is explicit by finite exhaustive search with fixed public tie breaking.

**Proof.** First observe that r(A)<=N_i(A) for every i. An i-panel contains at most N_i(A) elements of A because x_i is injective on that panel. Thus |A|<=N_i(A)P_i(A)<=N_i(A)P(A). Consequently V(A)>=r(A)^m.

A panel with a=|A intersect U|<r(A) can be removed while increasing r. It removes a elements and at least one occupied panel, so the new ratio is at least (|A|-a)/(P(A)-1)>|A|/P(A). The remainder is nonempty: a<r(A)<=|A|. This operation never increases any N_i. Repeating terminates and enforces (b).

Start with A=Omega. Since its panels all have p elements, r(A)=p/m. After enforcing (b), look for a nonempty B subset of A with

    N_i(B)<=K(A)^(-1/(48m)) N_i(A) for some i,
    r(B)>m^(-10)r(A).

If there is no such B, stop. Otherwise replace A by the first such B, enforce (b) again, and continue. Call this a restrictive step; the panel removals themselves are not counted as restrictive steps.

At each restrictive step, r loses a factor of less than m^10. Hence after t<=J such steps it is at least

    (p/m)*m^(-10t) >= sqrt(p)/m,

using p>=m^(20J). Also the volume changes by

    V(B)<=V(A) K(A)^(-1/(48m))
         <=V(A)^(1-1/(48m^2)),

because K(A)>=V(A)^(1/m). Panel removals can only reduce this volume further.

If J restrictive steps occurred, these inequalities and V(Omega)<=p^(mW) would give

    log V(A) <= mW log p * exp(-J/(48m^2))
              <= mW log p * (4W)^(-100/48)
              < (m/4) log p.

On the other hand r(A)>=sqrt(p)/m implies

    log V(A)>=m log r(A)>=m*((log p)/2-log m)>(m/4)log p,

since p>=m^(20J)>m^4. This is a contradiction. Thus the procedure stops before J restrictive steps. The stopping condition is (c); (a)-(b) were preserved. Finally P(B)<=P(Gamma), so |B|=r(B)P(B)<=m^(-10)rP(Gamma)=m^(-10)|Gamma|. QED.

The argument never compares the optimized K to the size of the original Omega. That comparison was an invalid shortcut in an earlier working derivation and is unnecessary here.

The finite supplement is in [the subset program](artifacts/core_checks.py), [the independent ternary-state program](artifacts/core_independent.py), and [their combined rerun](artifacts/core_check.py). They verify the two elementary core inequalities on all nested nonempty subsets of [2]^2, [3]^2 and [2]^3. Their output is CORE_ALGEBRA_CHECKS_PASS. These small grids do not meet the large-prime hypothesis and are not certified members of the private-hard class sequence. They supplement the written all-parameter proof only.

Exact finite output (m,p,number of nonempty A,valid small-panel removals,valid volume contractions): (2,2,15,0,44), (2,3,511,18,14289), (3,2,255,0,3310). Each program enumerates every A and every nonempty B subset of A; one uses bitmasks and nested submasks, the other ternary assignments and direct coordinate projections. No sampling is used.

## Replay the finite supplement

Use this argument list from the repository root.

```json
["python3","artifacts/core_check.py"]
```

Expected stdout includes CORE_ALGEBRA_CHECKS_PASS. This is the finite supplement in its stated scope, not an experimental verification of the all-parameter mathematical or privacy proof. The [archived results](artifacts/readback-result.json.md) refer to the original file layout.
