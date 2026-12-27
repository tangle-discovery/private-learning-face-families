---
kind: claim
evidence_artifacts:
  - artifacts/coatom_faces.py.md
  - artifacts/coatom_graphs.py.md
  - artifacts/coatom_check.py.md
rerun_command: ["python3", "-c", "import pathlib; p=pathlib.Path('artifacts/coatom_check.py.md'); exec(compile(p.read_text().split('```python\\n')[1].split('\\n```')[0],str(p),'exec'))"]
rerun_expect: "COATOM_COMPRESSION_CHECKS_PASS"
---

# Only coatoms need keys

This further reduces the explicit classes in proof.md while preserving their reference-setting lower bound and exact VC and Littlestone dimensions. It is a component below R0. The argument uses the written tagging and privacy proofs on that page; it does not import a new lower-bound theorem or claim a settlement.

Let F be any of the finite face families constructed there, with bottom empty, top U, rank h=m+1, m>=2, and every two-rank interval having r intermediate faces. Let f=|F| and let P be its coatoms, meaning the maximal proper faces; put s=|P|. Assume r>=(m+1)^4 for the privacy bound. The meet and join breadth of F are two, and its pairwise-intersecting subfamilies have nonempty intersection.

## The needed lattice facts

Every element is an intersection of coatoms. To see this, induct on its distance from the top. A coatom has this property. Any lower face A has two different covers B,C: extend upward two ranks and use r>=2. Their meet is A, since both cover A and are distinct. Apply induction to B,C. The top is the empty intersection. The meet-breadth-two property then reduces any such intersection to at most two coatoms. Hence

    s+1 <= f <= 1+s+binom(s,2).                       (CT1)

This also separates each cover A<B by a coatom D with A subset D and B not subset D: otherwise intersecting all coatoms above A would contain B, contradicting A's representation.

Along any full chain R_1<...<R_(m+1)=U of nonempty faces, choose for j=2,...,m+1 a coatom D_j containing R_(j-1) and not R_j. These coatoms are distinct. For k<j, D_k does not contain R_k, whereas D_j contains R_(j-1) and hence R_k. The same argument including the bottom-to-first-face cover gives s>=m+1.

## An explicit smaller binary class

Set

    kappa=100f, k=10m*kappa^2,
    Q=the least power of two at least f*k.

Choose kappa distinct keys in F_Q, and disjoint k-coordinate sets S_B for every nonempty B in F. For each coatom D in P specify a key x_D and an affine function A_D:F_Q->F_Q; specify one further affine function T. Define

    c_D=sum_{E in P: E intersect D=empty} x_E,
    f_B=T+sum_{D in P: D contains B} c_D*A_D.

The list w_B contains the ordered tags (x_D,A_D) for those coatoms D not containing B. Inputs and labels are exactly the finite missing-bit-compatible format in proof.md: an ordinary input is (B,w,a,b), a in S_B, b in F_Q, and its label is 1 exactly when w=w_B and b=f_B(a). There is also the zero-labeled dummy point. Call the class K(F).

The reference sheet U displays every coatom tag, and its line is T. Thus distinct parameter assignments give distinct functions, and the exact class size is

    |K(F)|=Q^2*(kappa*Q^2)^s.                        (CT2)

From (CT1), s>=m+1 and the least-field choice,

    log |K(F)|=Theta(s log s),

with absolute two-sided constants. In the main proof's all-proper-face class the identical f,kappa,k,Q are used but there are f-2 tags. Since m>=2, there are proper non-coatom faces, so s<f-2. Equation (CT2) proves a strict reduction in the actual number of distinct functions at the same field size.

## Exact VC and Littlestone dimensions

VC(K(F))=2. If three distinct inputs can all be positive, choose two bases whose join equals the join C of all three. Their lists determine w_C. In moving from a base B to C, every removed adjustment belongs to a coatom not containing C and is visible in w_C. Every key in its coefficient is disjoint from nonempty B and hence also visible at C. Thus the two positive inputs determine two evaluations of the affine line f_C at distinct coordinates, determining that line, the line at the third base and its list. Positivity of the chosen pair forces positivity of the third input, excluding shattering. As in proof.md, distinct inputs which are simultaneously positive have distinct coordinates: different bases have disjoint coordinate sets, and within a base one coordinate has only one correct list and positive height. Two arbitrary reference-sheet evaluations shatter two points, proving equality.

The same join-maintenance online learner in proof.md makes at most m+2 mistakes, so LD(K(F))<=m+2. Here is a matching tree for the smaller class. Set all adjustments to zero. Along the full chain above, leave the keys of D_2,...,D_(m+1) unspecified and fix every other key. Two queries at R_1 can independently fix two values of T. The unspecified keys are all hidden there. At R_j, exactly the witness keys D_2,...,D_j have become visible. Use already chosen keys in their positions and the baseline value for D_j, with height T(a). Choosing the new key equal to or different from that baseline realizes either branch. Later witness keys are still hidden. This gives m further binary levels after the two line queries. Consequently

    VC(K(F))=2,   LD(K(F))=m+2.                      (CT3)

## The full improper randomized lower-bound transfer

Use the same uniform maximal-chain word task as proof.md: dummy mass 1/2, and uniform mass on its m nonempty proper members otherwise. Its final hidden face I=F_m is always a coatom. Choose the target uniformly and independently of the word-task records. The missing-bit sampling transformation, privacy by recordwise replacement and the final post-processing are unchanged.

Test only coatom candidates D, while keeping one row for each nonempty face B. For the real final face I, changing x_I changes neither a training list nor a training line: each training B is contained in I, so any coatom containing B intersects I. Conditional on every other parameter and the predictor, x_I remains uniform. At most f-1 rows select keys; I is discarded with probability less than (f-1)/kappa<1/100.

For a wrong candidate D disjoint from I, condition on all keys, all adjustments except A_I and on M=T+c_I*A_I, as in proof.md. A_I remains uniform affine. Each training list omits A_I, and its line depends only on the conditioned data. Changing x_D by a nonzero Delta shifts every hidden-sheet trial line by Delta*A_I plus a fixed affine function, because I is a coatom containing each hidden B and is disjoint from D. Every incorrect-key score has mean 1/2 and variance 1/(4k). Its probability of reaching 4/5 is less than 3/k.

There are at most s*kappa*m such cells, so the union failure probability is less than

    3*s*kappa*m/k <3/1000,

using s<f and kappa=100f. PAC accuracy with probability 9/10 supplies some hidden row with original-key score at least 4/5. Therefore, with probability at least887/1000, I survives and no surviving coatom is disjoint from I. The Helly decoder of proof.md works on this smaller survivor family too: take the survivors meeting every survivor, whose common intersection is nonempty and contained in I. This yields a word in I, with success at least17/20.

The word-task privacy calculation is independent of the number of tagged faces. It gives, for replacement (1,delta)-privacy,

    17/20 <= m*mu/r + m*delta*(mu-1)/(e-1),
    mu=(1+(e-1)/(2m))^n.

For delta=n^(-1.1), the elementary inequalities proved in proof.md imply

    n>(m log m)/40,  m>=2^60.                        (CT4)

Thus (CT4) is valid for every realizable (1/10,1/10)-PAC learner of K(F), including improper randomized learners. No target or preprocessing randomness depends on the input word-task chain. The finite-domain, replacement-adjacency and delta conventions are exactly the reference ones.

## The resulting sequence and its precise rung

Take F=F_m from proof.md, with q the least power of two at least (m+1)^4, r=q+1, rank-three generalized-quadrangle seed and m-2 power lifts. Write u_j for its universe sizes, a_j for its common coatom size and s_j for its number of coatoms. They have exact recursions

    u_2=r((r-1)^2+1), a_2=r, s_2=u_2,
    u_(j+1)=r^(u_j),
    a_(j+1)=r^(a_j),
    s_(j+1)=s_j*r^(u_j-a_j).

A maximal proper lifted face has an old coatom as its free coordinate set, which proves the last two formulas. Equations (CT2)-(CT4) specify a fully explicit class sequence and its size and dimension bounds. Since s_m>=m+1, its size tends to infinity and its logarithm is superpolynomial in its constant VC dimension.

This still does not reach R0. For any family here, (CT1) places f-2 between s and O(s^2). Replacing f-2 tags by s tags therefore changes the triple logarithm of class size by at most O(1). For this tower family the triple logarithm still grows much faster than m log m, while the general LD learner gives SC=O(m log m). More generally the dual of face-obstruction.md bounds s from below by a_(m+1) there, since meet-breadth two becomes join-breadth two. Its log is at least5m log m. Together with (CT3), this again rules out S3 for the unchanged family axioms, even after the coatom compression. This restricted-route statement is not a refutation for arbitrary classes.

## Independent finite certificates

Two small face-incidence classes are checked, not full tagged private-hard instances. The seed is the four-point square with its four edges, singletons, empty set and full set. The next example is its binary power lift. The exact tuples (|C|,VC,LD,faces,coatoms,covers) are

    (4,2,2,10,4,16), (16,2,3,66,16,160).

[coatom_faces.py](artifacts/coatom_faces.py.md) generates the free-coordinate faces and computes all joins, meets, covers, coatom representations and separating witnesses. [coatom_graphs.py](artifacts/coatom_graphs.py.md) instead generates the Q4 graph cells whose varying axes are adjacent in the original square, and checks the lattice assertions by set operations. The first computes VC from all coordinate-subset traces and LD by the version-space recurrence; the second uses trace partitions and a depth decision game. Both enumerate the complete finite classes and return matching hashes of the entire face sets, with every two-rank interval checked to have exactly two intermediates. The [combined rerun](artifacts/coatom_check.py.md) returns COATOM_COMPRESSION_CHECKS_PASS. These thickness-two examples supplement the coatom argument; they do not meet the large-r privacy hypothesis and supply no separate privacy bound.

## Replay the finite supplement

Use this argument list from the repository root.

```json
["python3", "-c", "import pathlib; p=pathlib.Path('artifacts/coatom_check.py.md'); exec(compile(p.read_text().split('```python\\n')[1].split('\\n```')[0],str(p),'exec'))"]
```

Expected stdout includes COATOM_COMPRESSION_CHECKS_PASS. This is the finite supplement in its stated scope, not an experimental verification of the all-parameter mathematical or privacy proof. The [archived results](artifacts/readback-result.json.md) refer to the original file layout.
