---
kind: check
evidence_artifacts:
  - artifacts/wreath_probe.py
  - artifacts/wreath_independent.py
  - artifacts/wreath_check.py
rerun_command: ["python3","artifacts/wreath_check.py"]
rerun_expect: "WREATH_CHECKS_PASS"
---

# Compact alternatives tested and rejected

This page records finite diagnostics, not a private lower bound. The highest proved rung of the run remains the smaller face-family component in proof.md.

Let G be the group of automorphisms of a rooted p-ary tree of depth m whose local permutations are cyclic rotations. For j=0,...,m-1 let a_j add one modulo p to the j-th digit precisely when all preceding digits are zero. These generators generate the iterated regular cyclic wreath group. Put P_j=<a_i:i!=j>. The gallery class has targets the cosets G/P_0 and queries the cosets G/P_(m-1), and labels reachability through consecutive coset-incidence levels; duplicate functions are merged.

The two programs give these exact finite values:

| m | p | group order | distinct concepts | VC | LD |
|---|---|---|---|---|---|
| 2 | 3 | 81 | 27 | 2 | 2 |
| 3 | 2 | 128 | 8 | 3 | 3 |
| 4 | 2 | 32768 | 16 | 4 | 4 |

The [first program](artifacts/wreath_probe.py) closes the explicit leaf permutations under the generators, computes cosets by Cayley components, and forms reachability as bitsets. It prints static shattered-set witnesses. For the two binary cases, the witness meets the leaf-count upper bound LD<=log|C|, certifying both dimensions. For the ternary case it exhausts static triples and uses the exact version-space depth recurrence.

The [independent program](artifacts/wreath_independent.py) enumerates every assignment of local rotations to the rooted-tree nodes, giving p^(1+p+...+p^(m-1)) permutations without BFS. The subgroup omitting level j consists exactly of local rotations above level j, and below that level only at nodes whose j-th digit is zero; rotations at level j vanish. Ancestor rotations move the prefixes above j, and the remaining generators generate full cyclic tree automorphisms in the zero child of each such prefix, proving this subgroup description. It computes cosets directly from these independently enumerated subgroup elements, and composes set-valued incidence relations. Static shattering is checked on trace tuples. In the ternary case any two distinct nonconstant positive queries share at most one target: the learner predicting zero except on already observed positives identifies the target after two distinct positive queries, proving LD<=2. In the binary cases static VC reaches the distinct-target bound.

The [combined rerun](artifacts/wreath_check.py) compares all listed invariants. It passed from the delivered Markdown artifacts with decisive stdout WREATH_CHECKS_PASS. These examples reject the hoped-for VC-two property. They do not establish an all-m VC formula or rule out every variant of wreath groups.

A separate, single-implementation diagnostic for the unrestricted truncated word algebra over F_2 gave, at m=3 and truncation degree 4, group order 16384, 1024 atoms and tops, and 256 distinct functions, with a shattered triple. The triple and witness rows were retained locally; that diagnostic is not offered as an independent dimension certificate or a general impossibility theorem.

Other current obstacles, not claimed theorems: sharing a short seed among all exposed tags can reveal the hidden adjustment; sparse active tags chosen from the hidden chain invalidate the independent-randomness postprocessing reduction. Quotienting the coordinate power by a code must preserve affine intersections and the pairwise Helly decoder, not only pairwise linear intersections. Generic polynomial-vector-field quotients introduce identities whose effect on coset-cycle exclusion is unproved. None of these observations is promoted to a universal lower or upper bound.

A different, unproved candidate direction is the dual class of unions of k intervals: concepts are points t in a long ordered set and query labels ask whether t lies in a supplied k-interval union. Its VC can be logarithmic in k while LD grows with the ordered set. A polynomial-in-k approximate-private lower bound at an appropriate class size could matter for S3; no such lower bound has been proved here. Standard Boolean-composition upper bounds and the possibility of an improper learner must be accounted for before investing further.
