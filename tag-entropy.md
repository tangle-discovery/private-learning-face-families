---
kind: claim
evidence_artifacts:
  - artifacts/parallel_words.py
  - artifacts/parallel_grid.py
  - artifacts/parallel_check.py
  - artifacts/parallel-result.json
rerun_command: ["python3","artifacts/parallel_check.py"]
rerun_expect: "PARALLEL_KEY_ENTROPY_CHECKS_PASS"
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2610.23160","page":3,"sha256":"8a318523404d824834a9d9aa7ac6b9018d374df1def5190eb89068455a3e596e"}]
---

# Conditional secrecy still forces many independent keys

Correlating the coatom keys cannot remove the tower-size obstruction while retaining the exact hidden-key step of the existing reduction. This statement applies to a specified restriction of the tagged construction. It is not an impossibility theorem for other lower-bound arguments or all small private-hard classes, and it does not improve the run's component rung.

The observation is stronger than saying that the reference sheet displays every key. It uses only the visible lists at singleton sheets, so removing the reference and coatom sheets from the training distribution does not avoid this particular obstruction.

## The secrecy hypothesis and a partition

Let F be a finite set family containing all singletons of its universe U. Give every coatom I a key Z_I with alphabet K of size kappa>=2. The keys may have any joint distribution. At singleton sheet {b}, the tagged input displays all keys

    V_b=(Z_D : D is a coatom and b not in D).

Assume first the following exact property, denoted (S): for every coatom I and every b in I, conditional on V_b the key Z_I is uniform on K, almost surely. This is weaker than the true-key argument's uniformity after conditioning on the other parameters and the training sample. The averaged-entropy variant below weakens this per-pair assumption. We make no claim beyond the explicitly stated posterior conditions.

Suppose I_1,...,I_R are nonempty, pairwise disjoint coatoms partitioning U. Fix b_j in I_j. Every other partition member I_i, i!=j, misses b_j, so its key is displayed in V_(b_j). Taking conditional expectations in (S) therefore gives

    Pr[Z_(I_j)=a | (Z_(I_i))_(i!=j)] = 1/kappa

for every a in K, almost surely. Conditioning on only the earlier partition keys also gives probability 1/kappa. The probability chain rule now proves that every vector of R keys has probability kappa^(-R). Thus these R keys are mutually independent and uniform, even though keys outside this partition may be correlated with them. In particular,

    number of possible partition-key vectors = kappa^R,
    entropy of the partition keys = R log kappa.        (E1)

More generally, if every conditional atom in (S) is at most rho, then every joint partition-key vector has probability at most rho^R, so the support has size at least rho^(-R). This follows by the same conditional-expectation and probability-chain-rule calculation. No asymptotic or privacy theorem is being imported into this elementary probability statement.

## Every power lift has a large partition of this kind

Let F_old be a family containing the empty set, its full universe U_old and all singletons, graded under inclusion with rank h. Put u=|U_old| and let A be an old coatom of size a. In its power lift from proof.md, on [r]^U_old, for every assignment t on U_old minus A define

    I_t={w : w_x=t_x for every x outside A}.

Each I_t is a coatom: above a singleton word, the lifted interval is order-isomorphic to F_old, and A has old rank h-1. Different assignments give disjoint nonempty sets. Every word has exactly one assignment outside A, so the I_t partition the entire new universe. Their number and common size are exactly

    R=r^(u-a),          |I_t|=r^a.                     (E2)

Consequently (S) forces at least R log kappa bits of key entropy in any such lift. This is a bound for arbitrary key distributions, rather than only linear or bounded-independence codes.

Consider specifically a subclass obtained by restricting the parameter assignments of the coatom-tag class in coatom-compression.md. It may omit reference or higher-rank query sheets but retains all singleton sheets and their full visible lists. Distinct partition-key vectors yield distinct functions. Indeed, if the key at I_t differs, choose b in another block. That key is visible at {b}, so the two correct lists there differ. Each target has a positive input at that sheet for every allowed horizontal coordinate, by using its correct line value. An input positive for one correct list is negative for the other. Thus, writing M for the number of distinct concepts, (E1) implies

    M>=kappa^R.                                        (E3)

No injectivity of all adjustment parameters is needed for this bound. Retaining only singleton query sheets is sufficient for its injectivity argument. We do not assert that those sheets alone preserve the original private lower bound.

## An averaged entropy version

Here H denotes base-two Shannon entropy of a finite random variable. Suppose all old coatoms have size a, as in the family used here. The new coatoms split into equal parallel classes of R=r^(u-a) members. Define

    h = average over new coatoms I of
          average over b in I of H(Z_I | V_b).

The randomness of the parameters is independent of these averaging choices, as in the original construction. Without assuming (S), one still has

    entropy of all keys >= R h,
    |C| >= 2^(R h) under the full-list semantics.        (E3a)

To prove this, choose a parallel class P whose average of the displayed conditional entropies is at least h. For each I in P choose b_I in I attaining at least the average for that I. All other P-keys belong to V_(b_I). Conditioning on more information cannot increase entropy, so

    H(Z_I | Z_(P minus I)) >= H(Z_I | V_(b_I)).

The entropy chain rule and this same monotonicity give

    H(Z_P) >= sum_(I in P) H(Z_I | Z_(P minus I)) >= R h.

The support of Z_P has size at least 2^H(Z_P), and distinct support vectors give distinct functions by the preceding singleton-list argument. This proves (E3a) for arbitrary joint key distributions. The entropy identities used here follow directly by writing joint entropy as a sum of successive conditional entropies; no independence is assumed.

The averaging distribution agrees with the original uniform maximal-chain choice for these lifted families: the final coatom I is uniform, and the first singleton b is uniform conditional on I. Here is a count establishing that fact. In the rank-three seed, every coatom has r maximal chains below it and every incident singleton-coatom pair has one. If t_j is the common number of maximal chains below a stage-j coatom of size a_j, then every lifted coatom has r^(a_j) singleton choices and t_j chains above each such singleton. Thus t_(j+1)=r^(a_j)t_j is common to all lifted coatoms, and the number through a fixed incident singleton is common as well. Induction proves the asserted distribution. This uses only the stated uniform coatom sizes and the interval isomorphism of a power lift.

For example, if (S) holds for at least a fixed fraction 1-eta>0 of these incident singleton-coatom pairs, then h>=(1-eta)log kappa. A positive constant lower bound on this average entropy is enough for the asymptotic obstruction below. This is a specified way to allow exceptional pairs, not a conclusion about every possible decoding success condition.

## Consequence for the tower family, including correlated adjustments

Use exactly the lifted generalized-quadrangle family of proof.md, with rank m+1 and r=r_m>=(m+1)^4. Write u_j for its stage-j universe size and a_j for its common coatom size. Coatom-compression.md proves

    u_2=r((r-1)^2+1),       a_2=r,
    u_(j+1)=r^(u_j),        a_(j+1)=r^(a_j).

For every j>=2, a_j<=u_j/2. The base case holds for r>=2. If it holds at j then a_(j+1)/u_(j+1)=r^(a_j-u_j)<=r^(-u_j/2)<=1/2, proving the induction.

At the final lift, (E2)-(E3) therefore give, for m>=3,

    log M >= R = r^(u_(m-1)-a_(m-1)),
    log log log M >= log u_(m-1)+log log r-1.            (E4)

Here log kappa>=1 was used; larger key alphabets strengthen the inequality. For m>=4, u_(m-2)>=u_2 and

    log u_(m-1)=u_(m-2)log r>=u_2 log r.

Since u_2>=r^3/4 and r>=(m+1)^4, (E4) implies the explicit lower estimate

    log log log M >= (m+1)^12 log(m+1)-1.               (E5)

Any parameter-restricted subclass and domain restriction of the same tagged construction has VC<=2 and LD<=m+2. The known general private learner, with the replacement-adjacency and self-consistent delta conversion given in proof.md, consequently gives SC=O(m log m) in the reference setting. Its source is [Moran-Yan, Theorem 1](https://arxiv.org/pdf/2610.23160#page=3); this upper bound is not a new result. Combining it with (E5),

    SC / log log log M = O(m^(-11)) -> 0.

The same asymptotic ratio holds under (E3a) whenever h is bounded below by a positive constant h_*. If h>=1 there is no loss. Otherwise |log h|<=|log h_*|, so for sufficiently large m, log log M>=log R+log h>=half of log R. The bound (E4) then loses at most one further additive constant, leaving the Omega(m^12 log m) denominator and the O(m^(-11)) ratio unchanged.

Thus these attempts to correlate keys, while keeping the stated posterior entropy and full-list premises, cannot reach even R0. Correlating the adjustments as well cannot defeat the key-support bound. A new reduction could escape by changing the posterior requirement, which lists are displayed, the family, or the hardness mechanism. Nothing here excludes those possibilities or refutes S1 for arbitrary classes.

## Keeping both exact posterior steps forces the full old prior

Here is an additional rigidity statement for the two conditioning steps actually used by the original proof. It concerns random parameters, not differential privacy itself. Let every coatom I have another coatom disjoint from it, as holds in every power lift because of its parallel partitions. Work over F_Q, take K to be a subset of F_Q of size kappa>=2, and write V=F_Q^2 for the vector space of affine functions. Let the joint law of the keys Z_I, adjustments A_I in V and reference line T in V satisfy both:

1. For every I, the key Z_I is uniform on K conditional on all other keys, all adjustments and T.
2. For every I, the adjustment A_I is uniform on V conditional on all keys, all other adjustments and M_I=T+c_I A_I, where c_I is the sum of the keys at coatoms disjoint from I.

Then the joint law is necessarily the full independent uniform law on all these parameters. Thus correlated priors cannot satisfy these two exact posterior premises while removing any parameter assignments. These premises are stronger than (S); a different reduction need not impose them.

For the proof, apply the conditional-expectation and probability-chain-rule argument to premise1, now conditional on all adjustments and T. It gives a uniform product key vector, independent of the affine parameters. Write mu for their joint affine law.

For every coefficient c attainable as c_I, premise2 makes mu invariant under the translations

    A_I -> A_I+u,       T -> T-c u,       u in V,

fixing all other adjustments. To see this directly, condition on the other adjustments and M_I. The displayed transformation fixes those conditioned variables and moves between the equally likely values of A_I. The statement holds on zero-mass fibers too because all their states have zero probability.

Since I has a disjoint coatom, varying that coatom's key realizes two distinct values c,c'. All key vectors have positive probability, and mu is independent of them, so mu is invariant under both corresponding translation families. Composing one translation with the inverse of the other gives

    A unchanged,       T -> T+(c'-c)u.

The nonzero scalar c'-c is invertible. Thus mu is invariant under every translation of T. Composing these with the first family makes mu invariant under every translation of A_I alone. Do this for all I. These coordinate translations act transitively on the finite space V^(s+1), where s is the number of coatoms. Hence every state has equal mu-mass, proving that mu is the full uniform product law and establishing the claim.

This identifies a precise limitation of retaining the original proof verbatim. Approximate posterior bounds need their own analysis; the preceding entropy argument treats one weaker full-list condition. A changed decoder or another hardness argument is not excluded.

## A shorter displayed word alone is insufficient too

There is a separate size obstruction that does not require displaying individual keys. Suppose all parameter assignments of the original coatom-tag class are still allowed, and the lines f_B are unchanged, but the displayed word w_B is replaced by any encoding of the parameters. Keep the semantics that each sheet has positive inputs exactly at its encoded word and correct line heights. Then, for a partition into R coatoms as above,

    M>=kappa^(R-1).                                    (E6)

To prove this, fix one atom b_i in each I_i. Set T=0, every adjustment A_(I_i)=1 (the constant affine function), and all other adjustments to zero. Fix all keys outside the partition and fix Z_(I_R). At sheet b_i exactly one of the nonzero adjustments contributes. Thus

    f_(b_i)=d_i+sum_(j!=i) Z_(I_j),

where d_i is a fixed sum of the nonpartition keys disjoint from I_i. Consequently

    (f_(b_i)-d_i)-(f_(b_R)-d_R)=Z_(I_R)-Z_(I_i).

The R-1 free partition keys are determined by these line differences. Any two different free-key vectors therefore give different line heights on at least one singleton sheet. The resulting concepts differ there regardless of their displayed encodings: unequal encodings have disjoint positive supports, while equal encodings and unequal heights also distinguish the functions. This proves (E6) in every characteristic, even when the characteristic divides R-1.

This result only keeps a large raw cardinality when the whole old line/parameter family is retained. A changed word encoding might alter VC and LD. Applying the previous O(m log m) comparison to such a new encoding additionally requires an LD=O(m) proof; it is not inferred from the old class. Restricting both the parameter support and the encoding while abandoning (S) is also outside these two obstructions.

## Finite supplements and their scope

Two programs independently construct all parallel classes above the four-point square. The free-coordinate program enumerates every word and outside assignment. The graph program instead takes connected components of the Cartesian Hamming graph when only the two axes of one old square edge may move. The wrapper compares the complete canonical block lists literally and also records their hashes. The programs check disjointness, coverage, sizes and exactly one missing key from each partition at each singleton. Their exact (alphabet size, points, coatoms, parallel classes, blocks per class, block size) values are

    (2,16,16,4,4,4),       (3,81,36,4,9,9).

These are finite partition certificates. The alphabet-three lift of a square has nonuniform thickness and is not asserted to be a private-hard face family. The entropy lower-bound entries in the output instantiate the written theorem for binary keys; they do not assert the exact minimum entropy subject to every parallel class at once, and the programs do not establish the all-distribution probability argument by enumeration. No new VC, LD or private sample bound is claimed for these two finite examples.

Save the [word program](artifacts/parallel_words.py), [graph program](artifacts/parallel_grid.py) and [combined replay](artifacts/parallel_check.py) at their displayed paths. From the repository root run this JSON argv:

```json
["python3","artifacts/parallel_check.py"]
```

It takes no input, exhausts both complete finite constructions and prints PARALLEL_KEY_ENTROPY_CHECKS_PASS. The [exact replay output](artifacts/parallel-result.json) is preserved. The all-parameter result is proved above and is restricted to the stated conditional-secrecy and tagging assumptions.
