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
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2611.39890v2","page":9,"sha256":"bcbfd8b4febe853a5c234ad61f8262e461b19fc311f1aaa8f093f3b767190843"},{"url":"https://arxiv.org/pdf/2611.39890v2","page":13,"sha256":"bcbfd8b4febe853a5c234ad61f8262e461b19fc311f1aaa8f093f3b767190843"},{"url":"https://arxiv.org/pdf/2610.23160","page":3,"sha256":"8a318523404d824834a9d9aa7ac6b9018d374df1def5190eb89068455a3e596e"}]
---

# A smaller seed for the face construction

This page proves a component result, below R0. It does not prove S1, S2 or S3. A symplectic generalized quadrangle replaces the first two stages of the face construction in Stemmer and Tsfadia. The resulting tagged classes remain too large to answer the question. The mathematical ingredients used here are classical finite symplectic geometry and the published tagging and erasure method. No novelty is claimed for those ingredients.

All logarithms are base 2 except `ln`. Privacy below means replacement adjacency on arbitrary length-n inputs, including inputs outside the realizable support. The lower bound applies to every improper randomized learner with epsilon 1, delta n^(-1.1), accuracy 1/10 and failure probability 1/10.

## 1. A coordinate-free decoder

Let F be a finite family of subsets of U with the following property: for every three members, their intersection equals the intersection of two of them. Then the intersection of any nonempty finite subfamily equals one of its members or the intersection of two of its members. Induct on the size of the subfamily. If the intersection so far is A intersect B, intersecting one further member C reduces the three members A,B,C to a pair. The cases of one and two members start the induction.

Consequently F has the pairwise Helly property: a nonempty pairwise-intersecting subfamily of nonempty members has nonempty total intersection.

Suppose S is a nonempty family of surviving nonempty sheets, an unknown I belongs to S, and every sheet of S intersects I. Define

    Z = {D in S : D intersects every E in S}.

Then I belongs to Z. Any two members of Z intersect, so their total intersection is nonempty. Choose, in a fixed public order, any u in that intersection. Since I belongs to Z, u belongs to I. Define the decoder on every input S: if S is empty, Z is empty or the indicated intersection is empty, output the first point of U instead. The success assumptions exclude those fallback cases. Thus the decoder is a total deterministic map, including on failed learning runs. It requires no coordinate representation. Its finite exhaustive supplement checks all meet-closed families of this type on at most four points; that computation supplements, rather than replaces, the preceding proof.

## 2. The rank-three seed

Fix a prime power q and let r=q+1. On V=F_q^4 use the alternating form

    B(x,y)=x1*y2-x2*y1+x3*y4-x4*y3.

Let U be the set of one-dimensional subspaces of V. A line is the set of one-dimensional subspaces in a two-dimensional totally isotropic subspace. Let F consist of the empty set, all singleton points, all such lines, and U.

The form is nondegenerate. A totally isotropic subspace W satisfies W subset W-perp, so dim W <=2. There are

    u = |U| = (q^4-1)/(q-1) = (q+1)(q^2+1)
      = r((r-1)^2+1)

points. Every line has r points. The lines through a point P correspond to the one-dimensional subspaces of P-perp/P, which is two-dimensional. Thus every point lies on r lines. Counting point-line incidences shows that there are exactly u lines. Distinct lines meet in at most one point.

Three distinct pairwise-collinear points lie on one line: their pairwise-orthogonal vectors span a totally isotropic subspace of dimension at most two. Three distinct lines that meet pairwise also meet in a common point. Otherwise their three distinct intersection points would be pairwise collinear but would span a triangle of three different lines, contradicting the previous sentence.

The family F is intersection-closed. For any three members, some two have the same intersection as all three. To check the latter assertion, an empty pair intersection suffices; otherwise discard a member equal to U or a duplicate if present. A singleton forces the common point, and three distinct pairwise-intersecting lines have one common point. These cases exhaust F.

Every maximal chain is

    empty < point < line < U.

In a two-rank interval there are exactly r intermediate members, with pairwise intersection equal to its bottom. The two possible intervals are empty-to-line and point-to-U. The first has its r points; the second has the r lines through the point.

Finally, joins exist because F is finite, contains U and is intersection-closed. The triple intersection property implies the triple join property. For members A1,A2,A3, put Ji=join of the other two. Two of J1,J2,J3 have intersection equal to the triple intersection. If those are Jj,Jk, that intersection contains Ai and is contained in Ji, so Ai subset Ji. Hence Ji is the join of all three, as well as of the pair defining it.

Thus this seed satisfies every part of the face-family lemma at m=2, with

    |F|=2u+2=2r((r-1)^2+1)+2.

For comparison, the published two-step power construction has universe r^r. The smaller seed uses O(r^3) points.

## 3. Raising the rank and counting every face

For a fixed alphabet of r letters, apply the following operation to an intersection-closed family F on X that contains empty, X and all singletons. Replace X by X'= [r]^X. For each S in F and every assignment a outside S, include

    C(S,a)={w : w_i=a_i for i outside S},

and include the empty set. Distinct free sets and distinct outside assignments give distinct nonempty sets, because r>=2. In particular, if u_t is the old universe size and f_t(a) counts its faces of cardinality a, then the exact recursions are

    u_(t+1)=r^(u_t),
    f_(t+1)(0)=1,
    f_(t+1)(r^a) += f_t(a)*r^(u_t-a) for every a,
    s_(t+1)=1+sum_a f_t(a)*r^(u_t-a),

where s_t=sum_a f_t(a). These formulas specify the counts even when the integers are too large to print in decimal.

Intersection closure follows by combining compatible letter prescriptions and intersecting free sets; incompatible prescriptions give empty. Every maximal chain begins with a singleton word. Above that singleton, taking free sets is an order isomorphism to the old family. Thus the maximum rank rises by one and all maximal chains have that rank. A two-rank interval above a nonempty bottom is an old two-rank interval. An interval beginning at empty and ending at rank two has one free coordinate and r singleton words. These observations also prove that every interval is graded and that the r alternatives intersect exactly in the bottom.

For three nonempty faces, either two prescriptions conflict, in which case their intersection is empty, or all three have a common compatible word. Their free-set intersections then reduce to two by the old property, so the same is true of the three faces. The join property follows by the argument in Section 2. Hence the operation preserves all required face-family properties.

For a given m>=2, choose q to be the least power of two at least (m+1)^4, put r=q+1, start with the rank-three seed, and perform m-2 power operations. Denote the final family by F_m and its universe by U_m. It has maximum rank m+1. The exact initial size distribution is

    f_2(0)=1, f_2(1)=u_2, f_2(r)=u_2, f_2(u_2)=1,
    u_2=r((r-1)^2+1).

The recursions above give exact two-sided counts, not just upper bounds. In particular u_t <= s_t <=2^(u_t), and s_(t+1)<=1+s_t*r^(u_t).

To compare with the published family, let r0=(m+1)^4 and b_0=1, b_(t+1)=r0^(b_t). Its stage-t universe has b_t points. We have r<=3r0<=r0^2 and s_2<=56r0^3. For m>=2,

    100m*s_2 <=5600r0^4 <=r0^7 <=r0^(r0)=b_2.

Set D=100m. If s_t<=b_t/D, then

    s_(t+1)<=2s_t*r^(s_t)<=r0^(3s_t)<=r0^(3b_t/D)<=b_(t+1)/D.

Here 2s_t<=r0^(s_t), D>=200 and r0^(b_t/2)>=D justify the inequalities. Induction gives

    s_m <= b_m/(100m).

Since the published family contains all b_m singletons, this is a strict size improvement for every m>=2. It still has tower growth in m.

## 4. The tagged binary classes

The following tagging construction is the method of Stemmer and Tsfadia, reproved here to state precisely what the seed substitution consumes. Compare [the published construction](https://arxiv.org/pdf/2611.39890v2#page=10). The modifications are the smaller seed, a larger coordinate budget and the decoder of Section 1.

Write P=F_m without empty and U_m, N=|P|, s=N+2, kappa=100s, and k=10m*kappa^2. Let Q be the least power of two at least s*k. Work over F_Q, fix kappa distinct keys, and give every nonempty B in F_m a disjoint public set S_B of k coordinates. These sets exist since there are s-1 such B and Q>=s*k.

A target independently specifies, for each D in P, a key x_D and an affine function A_D:F_Q -> F_Q, and one further affine function T. Set

    c_D=sum_{E in P: E intersect D=empty} x_E,
    f_B=T+sum_{D in P: D contains B} c_D*A_D.

Let w_B be the ordered list of tags (x_D,A_D) for D that do not contain B. Inputs are (B,w,a,b), where B is nonempty, w has that list's format, a belongs to S_B and b belongs to F_Q. The target labels an input 1 exactly when w=w_B and b=f_B(a). Add one dummy input labeled zero. All domains are finite.

At B=U_m the list displays all N tags and f_B=T. Two different coordinates at that sheet distinguish T. Thus every parameter assignment gives a distinct function, and the class H_m has exactly

    |H_m|=Q^2*(kappa*Q^2)^N.                         (A)

Since Q is the least admissible power of two, kappa=100s and N>=m, this gives log|H_m|=Theta(N log N), with absolute constants.

Its VC dimension is exactly two. For the upper bound, suppose three distinct inputs can all be positive. Choose two whose bases have the same join C as all three bases. Their two lists determine w_C, since a tag is visible at C exactly when visible at at least one of those bases. For nonempty B subset C, w_C determines f_B-f_C: every summand lost in moving from B to C has D not containing C, so its adjustment is visible; every key in its coefficient is disjoint from nonempty B, so is also visible at C. The two inputs give two evaluations of f_C at distinct coordinates. They determine that line and hence the line and list at the third base. Therefore positivity of that pair fixes the third label, excluding shattering. For the lower bound fix all tags, use the correct list at U_m, and use two distinct coordinates. Prescribe T's two heights independently to agree or disagree with the proposed heights. All four labelings occur.

The Littlestone dimension is exactly m+2. For the upper bound predict zero until the first positive input. Then predict one exactly on that input and zero elsewhere until a second distinct positive input arrives. These initial phases make at most two mistakes, including arbitrary repetitions of the first input. As above, the two positives determine the line and list at their join C. Predict exactly on bases contained in C and zero elsewhere. Any further mistake is a positive at a base outside C and strictly enlarges the join; the list and line can be updated from the new positive. Starting from a nonempty C allows at most m enlargements in a graded family of rank m+1. There are at most m+2 mistakes.

For the lower bound fix a full nonempty chain R1<...<R_(m+1)=U_m. Set all adjustments to zero, so every line is T. Fix every key off this chain to a baseline. Two distinct coordinate queries at R1, with proposed height zero, can receive all four labelings by prescribing two values of T. Choose one such T after each pair of branches. Then query R2,...,R_(m+1), always proposing T(a). At Rj, the key of R_(j-1) becomes visible for the first time; use its baseline value in the query list and the already chosen keys in earlier visible positions. Choosing the new key equal to or different from the proposed baseline realizes either label. Later chain keys remain hidden. This constructs a complete shattered tree of depth m+2.

The tagged classes are strictly smaller than their published counterparts with least admissible fields. In fact s_m is smaller by at least the factor 100m. Even with k=10m*kappa^2, their field threshold 100000m*s_m^3 is less than the old threshold 10000*s_old^3. The least admissible power of two Q is therefore no larger, the key alphabet is smaller, and the number of tags is smaller. Formula (A) gives strict inequality of class sizes. This comparison does not claim improvement over the separate Section 6 construction.

## 5. A reference-setting lower bound with explicit constants

Choose a maximal chain empty=F0<F1<...<Fm<F_(m+1)=U_m uniformly. A word-task record is dummy with probability 1/2, and otherwise is a uniformly chosen F_j, j in [m]. Conditional on the chain the n records are independent. Success means outputting an element of Fm.

First reduce learning H_m to this task. Independently choose a uniform target, meaning all keys and affine functions above are uniform. Map a dummy record to the labeled dummy. Map a sheet B to a random coordinate a in S_B; write z=f_B(a), set the last bit in a fixed binary encoding of z to one to obtain b, and label (B,w_B,a,b) by the original last bit of z. These examples are i.i.d. and realizable by the chosen target. A fixed target and coupled coordinate randomness map neighboring inputs to neighboring labeled inputs, so the transformation preserves replacement (epsilon,delta)-DP. After learning, use only the predictor and the independent target, which are permitted post-processing and independent side randomness.

Test each candidate D in P by trying all kappa values of its key, keeping every other target parameter fixed. In each row B, score the predictor on all k missing-bit examples generated by that trial target. Choose the highest-scoring key in each row using a fixed order for ties. Discard D if any row selects its original key. These are finite operations with no computational efficiency requirement.

Put I=Fm. Its original key remains uniform conditional on the training examples, predictor and other parameters: on every sampled sheet B subset I it affects neither the list nor the line. For a line summand indexed by D containing B, D intersects I, so x_I is absent from c_D. The whole trial-key table for I, without identifying the original key, is fixed. At most s-1 rows select keys, so I is discarded with probability less than 1/100.

Now fix the chain and condition on all keys, all adjustments except A_I, and M=T+c_I*A_I. The function A_I is still uniform affine, since T was independent uniform affine. Training lines and lists depend on these conditioned data alone, so condition also on the training sample and predictor. For a D disjoint from I and an incorrect trial key with difference Delta!=0, the line at any hidden B is g+Delta*A_I with g fixed. Its list is fixed too, because that list omits A_I. Thus the trial line is uniform affine conditional on the predictor and list.

At each coordinate its height is uniform, and the original last bit is uniform even after the displayed height is given. At two distinct coordinates the heights are independent. The indicators of correct predictions are therefore pairwise independent with mean 1/2. A cell's score has variance 1/(4k), and Chebyshev gives

    Pr[incorrect-key score >=4/5] <=25/(9k)<3/k.

Across all disjoint D, incorrect trial keys and m hidden rows, a union bound gives failure probability at most

    3*N*kappa*m/k < 3/1000.

If the predictor has error at most 1/10 on the half-dummy distribution, its average score over the hidden sheets is at least 4/5. Hence some hidden row selects the original key in every disjoint candidate's table, provided the preceding bad event does not occur. With probability at least

    1 - 1/10 - 1/100 - 3/1000 = 887/1000,

I survives and every surviving sheet intersects I. Section 1's decoder then outputs a word in I. In particular the word-task success probability is at least 17/20. This argument covers improper predictors: it used only their predictions on the finite domain. A randomized learner is covered by conditioning on its returned predictor.

For completeness, the word-task privacy bound is as follows. Fix a level j, replace its T_j records by dummy records, and call the resulting database S^(-j). Conditional on the other chain members, there are exactly r uniform alternatives for F_j. Any two alternatives intersect in F_(j-1). The erased database is independent of which alternative was chosen. For a fixed output word the chance of belonging to F_j minus F_(j-1) is at most 1/r. Replacement group privacy on the fixed original and erased databases gives the same event probability at most e^t/r + delta*(e^t-1)/(e-1), conditional on T_j=t. Since T_j is Bin(n,1/(2m)), put

    mu=E[e^T_j]=(1+(e-1)/(2m))^n.

The first-appearance events partition Fm. Summing over j gives

    17/20 <= m*mu/r + m*delta*(mu-1)/(e-1).          (B)

This uses privacy only on databases of size n, exactly as required.

Set delta=n^(-1.1). If n<=m/4, then mu<5/4 and mu-1<=(e-1)*n*mu/(2m). Also n*delta<=1 and m/r<=m/(m+1)^4<=2/81 for m>=2. The right side of (B) is at most (5/4)*(2/81+1/2)<17/20, a contradiction. Thus n>m/4.

Consequently m*delta<4^(1.1)*m^(-0.1)<5*m^(-0.1), and m/r<=m^(-3)<=m^(-0.1). Since e-1>1, (B) implies mu>=(17/120)*m^(0.1)>m^(0.1)/8. For m>=2^60,

    ln mu >=(ln m)/20.

On the other hand ln mu< n/m, because e-1<2. Therefore every learner in the reference setting uses

    n > (m ln m)/20 > (m log m)/40,     m>=2^60.    (C)

The constants and the large starting index are explicit. All classes are finite, have VC exactly two, and their logarithmic sizes tend to infinity, hence are superpolynomial in their constant VC dimension.

## 6. Where this stands on the ladder

The result is a smaller object consumed by the published Sections 2-5 method. It is below R0. It is not a new improvement to the best class-size lower bound.

Indeed, for m>=5, u_(m-1)>=r^(u_2), and log N>=log u_m=u_(m-1)*log r. Thus log log |H_m| grows much faster than any polynomial in m. The known upper bound for LD=m+2 gives SC(H_m)=O(m log m) in the reference setting; solving its dependence on delta=n^(-1.1) changes only the constant. Consequently

    (log SC(H_m))^2=O((log m)^2) << log log |H_m|,

which violates S3's required inequality at VC=2. The seed substitution cannot solve S3. Also log log log |H_m| >>m log m, so this sequence does not reach R0.

For the upper bound just used, [Moran and Yan, Theorem 1](https://arxiv.org/pdf/2610.23160#page=3) uses addition/deletion adjacency. Running it with epsilon 1/2 and delta n^(-1.1)/(1+exp(1/2)) gives replacement (1,n^(-1.1))-DP by two-step composition. At fixed accuracy/confidence its sufficient inequality has the form n>=K*d*(log d+1.1 log n+O(1)); n=A*d*log(d+1) satisfies this for a sufficiently large absolute A. This supplies the stated upper bound and does not refute S1 for arbitrary classes.

## 7. Exact finite checks and limits

The checked finite classes here are the seed incidence classes C_q={c_P : P in U}, with domain F and c_P(B)=1 exactly when P belongs to B. They are not the tagged private-hard classes H_m. For q=2 and q=3, the exact results are respectively

    (|C_q|,VC,LD,|F|)=(15,2,2,32), (40,2,2,82).

The first program constructs projective points and isotropic lines by pair spans; it computes VC by exhaustive coordinate subsets and LD by the full exact version-space recurrence with cardinality pruning. The second uses perfect matchings on six symbols for q=2 and RREF isotropic subspaces for q=3, checks VC by reachable trace partitions, and checks LD by a depth decision game. The written geometry proof above verifies the common abstract family, while the two programs use different finite representations and invariant algorithms. Both enumerate every relevant point, line and query of their finite instances. No finite computation is asserted to establish privacy or asymptotic hardness.

Artifacts: [pair-span checker](artifacts/gq_pairs.py), [independent checker](artifacts/gq_rref.py), [exhaustive decoder supplement](artifacts/decoder_check.py), [combined rerun](artifacts/check_components.py), [expected output](artifacts/expected.json). The command below reads the Python files in the published directory. The written arguments establish the all-parameter claims.

## Replay the finite supplement

Use this argument list from the repository root.

```json
["python3","artifacts/check_components.py"]
```

Expected stdout includes ALL_COMPONENT_CHECKS_PASS. This is the finite supplement in its stated scope, not an experimental verification of the all-parameter mathematical or privacy proof. The [archived results](artifacts/readback-result.json.md) refer to the original file layout.
