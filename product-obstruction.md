---
kind: claim
evidence_artifacts:
  - artifacts/product_direct.py
  - artifacts/product_patterns.py
  - artifacts/product_check.py
  - artifacts/product-result.json
rerun_command: ["python3","artifacts/product_check.py"]
rerun_expect: "FULL_PRODUCT_DIMENSIONS_PASS"
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2610.23160","page":3,"sha256":"8a318523404d824834a9d9aa7ac6b9018d374df1def5190eb89068455a3e596e"}]
---

# Independent products cannot amplify these families to S3

Standard full products on disjoint domains cannot turn the known large face/gallery constructions into an S3 example. This is an elementary dimension and size obstruction, not a refutation of S1 for arbitrary classes. It does not exclude correlated target subclasses, extra queries connecting different factors, or a larger class with additional hard structure. No new private lower bound is claimed.

## Product dimensions, without privacy assumptions

For finite nonempty classes C_1,...,C_s on domains X_1,...,X_s, define P on the disjoint domain of pairs (i,x), x in X_i. A target is an arbitrary tuple (c_1,...,c_s) and labels (i,x) by c_i(x). All choices of the factor targets are allowed. Then

    |P|=product_i |C_i|,
    VC(P)=sum_i VC(C_i),
    LD(P)=sum_i LD(C_i).                               (P1)

The cardinality identity follows because any difference in a factor can be tested on that block. For VC, a shattered set restricts in each block to a set shattered by that factor. This proves the upper bound, and the union of factor shattering witnesses proves equality because the target choices are independent.

For LD, run a deterministic realizable online learner separately on each block. A learner making at most d mistakes for a class of LD=d exists: predict the label whose remaining version space has larger LD. On a mistake the dimension drops, because two branches both retaining the old dimension would give a deeper complete tree. The block learners' mistakes sum to at most the sum of the factor dimensions. A complete tree deeper than this would force more mistakes: recursively take the branch opposite the learner's prediction, and use the concept realizing that path. This proves the upper bound. Conversely, concatenate complete shattered trees for the factors in a fixed order. Each branch is realizable by an independently chosen target tuple, giving the matching lower bound. These arguments include repeated isomorphic factors because their domain blocks remain distinct.

## The full-product obstruction

Let {C_m} be any sequence of finite classes such that

    VC(C_m)=2,       LD(C_m)<=m+2,
    L_m=log log |C_m|,
    L_m/(log(m+3))^2 -> infinity.                       (P2)

Choose arbitrary finite full products P_k of s_k>=1 factors C_(m_(k,i)). Suppose |P_k| tends to infinity and l_k=log|P_k| is superpolynomial in VC(P_k). Then, in the reference private-learning setting,

    (log SC(P_k))^2 / ((log VC(P_k))(log l_k)) -> 0.     (P3)

In particular P_k fails S3 at every sufficiently large k, and therefore cannot prove S2 or S1 either. The statement bounds the actual private complexity from above, rather than merely saying that one particular additive lower bound is insufficient.

Here is the proof. Suppress k and write

    s=s_k,       r=log s,       m_max=max_i m_(k,i),
    b=log(m_max+3),              L=log l_k.

By (P1), VC(P)=2s and D=LD(P)<=s(m_max+2). Use the known general private learner with SC(P)<=A D log(D+1), for an absolute A in the reference setting. The addition/deletion to replacement conversion and the self-consistent delta=n^(-1.1) substitution are stated in proof.md; the imported theorem is [Moran-Yan, Theorem1](https://arxiv.org/pdf/2610.23160#page=3). Thus, for a fixed constant K,

    log SC(P) <= r+b+log(r+b+1)+K = r+a,
    a=b+log(r+b+1)+K.                                  (P4)

The separation assumption, together with VC(P)=2s, says exactly that

    L/(r+1) -> infinity.                               (P5)

In particular L tends to infinity and r=o(L). Also b^2=o(L). To see this uniformly even when m_max oscillates, fix any eta>0. For all sufficiently large indices m, (P2) gives (log(m+3))^2<=eta L_m. If m_max is such an index, l(P)>=log|C_(m_max)| implies L>=L_(m_max), so b^2<=eta L. For the remaining finitely many m_max values, b is bounded while L tends to infinity. This proves the assertion on the entire sequence.

Since r=o(L) and b=o(sqrt(L)), eventually r+b+1<=2L. Therefore (log(r+b+1))^2=o(L), and a^2=o(L). Finally (P4) gives

    (log SC(P))^2 / ((r+1)L)
      <= 2r^2/((r+1)L) + 2a^2/((r+1)L)
      <= 2r/L + 2a^2/L -> 0.

The denominator is exactly (log VC(P))(log l(P)), proving (P3). This argument uses the global learner for the whole product. It does not assume that privacy delta can be kept unchanged in a naive factor-by-factor sample allocation.

The same proof works for a pool of several base constructions when they have VC2, LD<=m+2, and the limit in (P2) holds uniformly over the pool.

## Application to the current constructions

The tagged face families satisfy (P2): face-obstruction.md and the dual coatom argument in coatom-compression.md give log log |C_m|>=5m log m, while LD=m+2 and VC=2. The specific tower family has a much larger gap. The known VC2 gallery hard sequence also satisfies (P2), using LD<=m+1 and the selected-core bound log log |C_m|>m-2 in chamber-obstruction.md. Thus adding any number of independent blocks from these families, even using unequal indices, does not evade the single-family S3 obstructions while maintaining the required cardinality/VC separation.

This limits one natural use of Independent Class Packing. It does not rule out packing those classes into a different ambient class with new interactions or a larger Littlestone dimension. Restricting a full product to correlated target tuples can change VC and the size accounting, so that operation is also outside (P1)-(P3). The small-class/high-LD case needed for the global question remains open.

## Two independent finite certificates

Let B_N contain one target for each t in {0,...,N-1}, with an interval query I labeled by 1[t in I]. Include the empty interval. The two finite checks use the full products B_4 x B_4 and B_4 x B_8 on tagged disjoint domains. They certify exactly

    (domain size, |P|, VC, LD) = (22,16,4,4), (48,32,4,5).

The direct program enumerates intervals by endpoints, constructs the full truth table, computes VC by exhaustive trace-partition refinement with valid cardinality pruning, and computes LD by the exact version-space recurrence. The other program enumerates all binary patterns with at most one run, constructs the same table by membership, excludes shattering of every triple in one block and hence every five-query set, and directly checks a four-query shattering witness. For LD it checks every node and leaf of an explicit complete balanced tree and uses the cardinality upper bound. Those are different dimension certificates, not two calls to one shared routine.

The wrapper compares the complete literal query lists and concept truth tables, as well as all reported invariants. The first search covers all static query subsets through partition refinement; the second upper bound covers all five-query subsets by the two-block pigeonhole argument. The recurrence covers all reachable version spaces in these finite classes; the explicit-tree method supplies an independent LD certificate. The finite examples verify (P1); they do not establish privacy lower bounds or (P3) by experiment. The proof of (P3) is the all-parameter argument above.

Save the [direct program](artifacts/product_direct.py), [pattern/tree program](artifacts/product_patterns.py) and [combined replay](artifacts/product_check.py) at their displayed paths. From the repository root, execute this JSON argv:

```json
["python3","artifacts/product_check.py"]
```

It takes no external input and prints FULL_PRODUCT_DIMENSIONS_PASS. The [exact replay output](artifacts/product-result.json) is preserved. The global verdict remains UNKNOWN; these restricted-route obstructions do not improve the run beyond a component belowR0.
