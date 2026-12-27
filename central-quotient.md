---
kind: claim
evidence_artifacts:
  - artifacts/central_linear.py
  - artifacts/central_groups.py
  - artifacts/central_semidirect.py
  - artifacts/central_check.py
rerun_command: ["python3","artifacts/central_check.py"]
rerun_expect: "CENTRAL_QUOTIENT_CHECKS_PASS"
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2611.39890v2","page":28,"sha256":"bcbfd8b4febe853a5c234ad61f8262e461b19fc311f1aaa8f093f3b767190843"},{"url":"https://arxiv.org/pdf/2611.39890v1","page":12,"sha256":"9678fbe1dae61dc92e281fb7cc989de76ce1203dd218c561c38cc77a49331340"},{"url":"https://arxiv.org/pdf/2611.39890v1","page":13,"sha256":"9678fbe1dae61dc92e281fb7cc989de76ce1203dd218c561c38cc77a49331340"},{"url":"https://arxiv.org/pdf/2611.39890v1","page":17,"sha256":"9678fbe1dae61dc92e281fb7cc989de76ce1203dd218c561c38cc77a49331340"}]
---

# Central compression that preserves the local coset geometry

This supplies another smaller group for the lower-bound reduction, below R0. It changes the group, rather than recounting the same group. The preserved properties are proved directly. No final-class size improvement at R0 or above follows.

## A finite protected-products lemma

Let G be a finite group, P_1,...,P_m subgroups, Lambda>=2, and Z a central elementary abelian p-subgroup of dimension D. Set

    T={x_1...x_s: 0<=s<=Lambda, each x_j in the union of the P_i}.

Suppose |P_i|<=p^U and p>=m+1. Put b=Lambda(U+1) and t=b+1. Given any nonidentity z in Z, there is a subgroup N of Z with

    dim N >= D-t,
    N intersect T={1},
    z not in N.                                      (CQ1)

Indeed |T|<=(1+m p^U)^Lambda<=p^b. A uniformly random linear map Z->F_p^t sends any prescribed nonzero element to zero with probability p^(-t). A union bound over the nonidentity members of T intersect Z and z bounds the failure probability by (p^b+1)/p^(b+1)<1. Its kernel is the required N. This is also an explicit finite-search construction: choose the first matrix in a fixed order passing these tests.

Write pi:G->G/N, and P'_i=pi(P_i). Each P_i injects. Moreover pi creates no new identity which is a product of at most Lambda factors from these subgroups. If pi(x_1)...pi(x_s)=1, their product belongs to N intersect T and hence was already 1 in G.

If the intersection of all P_i is trivial, so is the intersection of all P'_i: representatives h_i in P_i of a common quotient element satisfy h_i h_j^(-1) in N intersect T, so all h_i coincide, and hence equal 1.

## Short induced cycles survive passage to the quotient

Make the typed coset graph with type-i vertices gP_i and edges when cosets of distinct types intersect. If the original graph has no induced cycle of length 4 through Lambda, neither does the quotient graph.

Here is the lifting argument, including possible changes of representatives. Take a putative induced quotient cycle of length s<=Lambda and a representative y_j of each edge intersection. Consecutive edge representatives differ by an element of the subgroup belonging to their common vertex. Choose lifts of these differences into the original subgroups; their cyclic product lies in N and is a product of s protected factors, so it is 1. Starting with a lift of one edge representative, these differences now lift the whole closed cycle to G. Each original vertex projects to its specified quotient vertex, so the lifted vertices remain distinct. Any chord upstairs would project to a chord downstairs, since types are preserved. Thus it is an induced cycle in the original graph, a contradiction. This proves the assertion also for cycles using more than two types.

The argument preserves local geometry; it makes no claim that the entire coset graph is unchanged or that every larger cycle is preserved.

## Applying the lemma to the paper's v2 group

Use the [v2 test group](https://arxiv.org/pdf/2611.39890v2#page=28), m>=5, Lambda=100m, C=Lambda^(m-1), and any prime p>=m+1. Write

    W=(4m)^(C+1), U=(4m)^(Lambda^(m-2)+1),
    A=(m-2)!, B=C/m, T_0=(A-1)^(B-1),
    t=Lambda(U+1)+1.

The all-parameter proof in [dimension.md](dimension.md) gives nilpotence class exactly C and an elementary abelian central subgroup Z=gamma_C(G) of dimension D>=T_0>=2^(C/8). It also proves Z intersect P_i={1} and that every deletion retraction kills Z.

The subgroup P_i is isomorphic to the count group on the other m-1 colors with the same arity Lambda. Counts on tests containing color i vanish on every such word; the remaining tests are precisely the smaller-color test family. The paper's elementary counting bound, with the harmless larger base 4m, gives |P_i|<=p^U.

Since log(4m)<=m and log(300m)<=3m for m>=5, one has

    log t <= log(3Lambda)+(C/Lambda+1)log(4m)
          <= C/100+4m <= C/50 < C/16.

The last inequality uses C>400m, which is immediate here. Consequently t<=2^(C/16)<T_0. Applying (CQ1) and protecting one fixed nonzero element of gamma_C produces a group G' with

    class(G')=C,
    log_p |G'| <= log_p |G|-T_0+t
                <= W-T_0+t,
    |G'| <= |G| / p^(2^(C/8-1)).                    (CQ2)

In particular this is a strict reduction in the actual group size, at the same prime. Every P_i still injects. Deletion retractions descend because they kill N; the panel generators retain order p and their root-count coordinates are unchanged. All induced-cycle exclusions through Lambda hold by the lifting argument above.

The coordinate-injectivity hypothesis of [field-reduction.md](field-reduction.md) follows directly from the descended retractions: changing a_i's exponent changes its own coordinate and fixes the others. The intersection hypothesis also holds by (CQ1). Thus the full realizability, VC<=2, LD<=m+1, rank charging and improper randomized replacement-DP lower-bound proof on that page applies to G', using either its actual exponent or the safe bound W. It gives n>(m log m)/40 at delta=n^(-1.1), for m>=2^60 and p>=m^(20 ceil(100m^2 ln(4W))).

## The other Section 6 properties are preserved too

For comparison with the v1 reduction, its decreasing-path count has degree m<C, and hence vanishes on gamma_C. The concatenation identity shows that right translation by gamma_C does not change any count of degree below C. The path count is therefore well-defined on G'. Its monic polynomial after appending a_m^s...a_1^s is unchanged. The [page-12 argument](https://arxiv.org/pdf/2611.39890v1#page=12) consequently gives incidence density at most m/p on both the atom and top sides, the same realizable populations P_g, p distinct concepts and VC exactly 2.

The [covariance estimate (7)](https://arxiv.org/pdf/2611.39890v1#page=13) is valid for every pair of subgroups X',Y' of G' to which that proof applies. Their generated group is a finite p-group of class at most C, so [Lemma B.1](https://arxiv.org/pdf/2611.39890v1#page=17) gives the same constant xi=2 p^(-1/2^(C-1)). Equivalently a representation of a quotient can be pulled back to G. Thus for the original angle-driven choice of p, the rank map (8) and the product-population privacy proof (9) also go through, with their same constants. We do not claim the angle constant is useful at the smaller prime; that case uses the independent proof in field-reduction.md.

These observations check the properties actually consumed by the two lower-bound reductions. The two final concept counts need not be ordered just because their underlying groups are ordered. The bound W-T_0+t still has the same leading triple-logarithmic scale as W, and this page proves no R0 improvement.

## Reproducible finite supplements and limits

[central_linear.py](artifacts/central_linear.py) exhausts every nonempty protected vector set of size below p^t in the cases (p,D,t)=(2,3,1),(2,3,2),(3,2,1). It finds a suitable map for respectively 7,63,36 sets.

[central_groups.py](artifacts/central_groups.py) constructs a four-dimensional affine unipotent group by matrix multiplication, and [central_semidirect.py](artifacts/central_semidirect.py) constructs it independently using Jordan-action coordinates. Killing its one-dimensional center preserves all products of at most four factors from the two cyclic generator subgroups. At p=3,5 the group and quotient orders are respectively (81,27),(625,125); the protected product sets have 53,521 elements. Both coset graphs are square-free before and after the quotient, with side sizes (27,9),(125,25). The [combined rerun](artifacts/central_check.py) returns CENTRAL_QUOTIENT_CHECKS_PASS.

These are independent finite group checks, not small members of the asymptotic private-hard class sequence. The general existence and size assertions (CQ1)-(CQ2) follow from the written counting and lifting proof, not from these examples. No priority claim is made for the elementary linear-map argument.

## Replay the finite supplement

Use this argument list from the repository root.

```json
["python3","artifacts/central_check.py"]
```

Expected stdout includes CENTRAL_QUOTIENT_CHECKS_PASS. This is the finite supplement in its stated scope, not an experimental verification of the all-parameter mathematical or privacy proof. The [archived results](artifacts/readback-result.json.md) refer to the original file layout.
