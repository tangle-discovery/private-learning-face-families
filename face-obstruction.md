---
kind: claim
evidence_artifacts:
  - artifacts/gq_pairs.py
  - artifacts/gq_rref.py
  - artifacts/decoder_check.py
  - artifacts/check_components.py
  - artifacts/expected.json
rerun_command: ["python3","artifacts/check_components.py"]
rerun_expect: "ALL_COMPONENT_CHECKS_PASS"
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2611.39890v2","page":9,"sha256":"bcbfd8b4febe853a5c234ad61f8262e461b19fc311f1aaa8f093f3b767190843"}]
---

# Shrinking the face family alone cannot reach S3

The entire Sections 2-5 tagging route, with its stated face-family axioms and r>=(m+1)^4, cannot settle S3, however efficiently the family is constructed. This does not refute S1 or S3 for arbitrary concept classes. It explains why the question’s face route targets R1 or R2.

Here is a general size bound for the required families. Let L be a finite graded lattice of rank h, with bottom of rank 0 and top of rank h. Assume that every two-rank interval has exactly r>=2 intermediate elements, and that every triple's join is already the join of a pair. Let a_h denote the following lower bound on the number of atoms:

    A=r(r-1),
    a_h = 1+(r-1)*(1+A+...+A^(h-2)),       h>=2.       (D)

**Theorem.** Every such lattice has at least a_h atoms. Every finite set family satisfying the face-family axioms of [Lemma 2.1](https://arxiv.org/pdf/2611.39890v2#page=9) therefore has at least a_(m+1) nonempty proper members. If its bottom is empty, its universe also has at least that many points.

First, the hypotheses apply to every interval. Each interval is a graded lattice, and its joins agree with those of L. Any element of rank at least two in an interval has at least two lower covers: take a two-rank interval ending at it. Two distinct lower covers have join equal to the element. Induction on rank consequently expresses every element as a join of atoms of that interval. In particular all intervals are atomistic. For the bound below, this also explains the interpretation of rank-two elements as lines.

Two distinct atoms lie on at most one rank-two element. If they lie on one, their join is that element, so any other such element must equal it. Also, three distinct atoms that are pairwise on lines must all be on a single line. Otherwise the three pair joins are distinct rank-two elements, whereas the join of all three is strictly higher than rank two, contradicting the triple-join hypothesis.

For h=2 the claim is exactly the assumed thickness: there are r atoms. For h>=3, fix a line ell. It contains r atoms. For any atom x on ell, the interval [x,top] has rank h-1 and satisfies the same hypotheses. By induction it has at least a_(h-1) atoms. These are exactly the lines through x. Each such line other than ell contains r-1 atoms outside ell, and different lines through x give different outside atoms. An outside atom cannot be collinear with two different atoms x,y on ell: that would make three pairwise-collinear atoms on three different lines. Thus all the outside atoms just counted, over all x on ell, are distinct. We obtain

    number of atoms >= r + r*(r-1)*(a_(h-1)-1).       (E)

Subtracting one from (E) gives the recurrence b_h>=A*b_(h-1)+(r-1), with b_2=r-1. Its solution is exactly (D). This proves the theorem.

For a set family, intersection closure and the presence of the full universe give a lattice. Equal lengths of all maximal chains imply gradedness: two different-length chains to the same member could be extended by the same upper chain, contradicting the global length condition. The two-rank interval condition in Lemma 2.1 applies to all such intervals by extending a chain to a maximal one. Its join assertion is precisely the hypothesis above. Distinct atoms are disjoint nonempty sets, so each contributes a different point of the universe. For h=m+1>=3 all atoms are nonempty proper members.

At h=3 the lower bound is

    a_3 = r*((r-1)^2+1).

The symplectic generalized-quadrangle seed in proof.md attains this bound exactly. Thus its polynomial-size replacement is optimal for the rank-three seed under these axioms, not merely smaller than the power construction.

Now set h=m+1, m>=2 and r>=(m+1)^4. Let N count nonempty proper faces. From (D),

    N >= (r-1)*(r*(r-1))^(m-1),
    log N >= (2m-1)*log r - m >= 5m log m.            (F)

The final inequality uses r-1>=r/2, log r>=4 log(m+1)>=4 log m, and m>=2. The exact additive terms in (D) only strengthen it.

For any such family, the tagged binary class has VC=2 and LD<=m+2 by the arguments reproduced in proof.md Section 4. Its exact size formula gives log|H_m|>=N. In the reference setting, the known general private learner therefore satisfies SC(H_m)=O(m log m), while (F) implies

    log log|H_m| >=5m log m.

Consequently

    (log SC(H_m))^2=O((log m)^2) < log log|H_m|

for all sufficiently large m. At v=max(VC,2)=2, this is the opposite of S3's required inequality. So no family satisfying these axioms and thickness r>=(m+1)^4 can make the unchanged tagged construction answer S3. Reaching S3 through this general area would require changing the reduction, its dimension upper bound or its structural axioms, rather than only improving the face count.

This is a written all-rank proof. The existing finite [pair-span program](artifacts/gq_pairs.py), [independent program](artifacts/gq_rref.py), [decoder supplement](artifacts/decoder_check.py), [combined rerun](artifacts/check_components.py) and [expected data](artifacts/expected.json) verify the equality cases r=3,4 at rank three and the seed substitution; they are not asserted to establish (D) by finite testing.

## Replay the finite supplement

Use this argument list from the repository root.

```json
["python3","artifacts/check_components.py"]
```

Expected stdout includes ALL_COMPONENT_CHECKS_PASS. This is the finite supplement in its stated scope, not an experimental verification of the all-parameter mathematical or privacy proof. The [archived results](artifacts/readback-result.json.md) refer to the original file layout.
