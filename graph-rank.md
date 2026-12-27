---
kind: claim
evidence_artifacts:
  - artifacts/join_check.py
  - artifacts/join_cycles.py
rerun_command: ["python3","artifacts/join_check.py"]
rerun_expect: "JOIN_CHECK_OK"
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2611.39890v2","page":23,"sha256":"bcbfd8b4febe853a5c234ad61f8262e461b19fc311f1aaa8f093f3b767190843"},{"url":"https://arxiv.org/pdf/2611.39890v2","page":26,"sha256":"bcbfd8b4febe853a5c234ad61f8262e461b19fc311f1aaa8f093f3b767190843"}]
---

# The gallery constructions have bounded Littlestone dimension

This observation closes one possible route: increasing only the field size in the published gallery construction cannot yield S1, S2 or S3. It is an upper bound for that construction, not a universal upper bound for arbitrary concept classes.

Let a finite directed acyclic graph have no directed path containing more than H vertices. Suppose its undirected graph has no induced cycle with length between 4 and 4H. Order its vertices by reachability, so an upper vertex reaches a lower one.

**Lemma.** Every pair having a common upper bound has a unique least common upper bound.

Suppose two distinct minimal common upper bounds x,y exist for a,b. They are incomparable. Choose four directed paths witnessing that x and y each reach a and b. Their induced subgraph has at most 4H vertices.

For each vertex z in that subgraph, let R(z) be the subset of {x,y} reaching z, and let T(z) be the subset of {a,b} reachable from z. Both are nonempty. Unless z is x or y, T(z) is a singleton: otherwise it is a common upper bound of a,b strictly below one of the two minimal ones. Partition the vertices into four parts:

    X: R(z)={x},          Y: R(z)={y},
    A: R(z)={x,y}, T(z)={a},
    B: R(z)={x,y}, T(z)={b}.

All parts are nonempty. Each is connected in the undirected subgraph. For X,Y follow a witnessing path back to its root; for A,B follow one forward to its endpoint. The required membership persists on those path segments.

An edge cannot join X to Y, since R grows by inclusion along a directed edge. Nor can an edge join A to B, since T decreases by inclusion. Each of the four witnessing paths crosses between the appropriate consecutive pair in the order X,A,Y,B,X. Choose edges for those four crossings and connect their endpoints within the four connected parts. There is a simple cycle visiting each part once. A shortest such cycle has no chord: a chord within one part shortens that part's segment, and a chord between consecutive parts shortens the crossing. The only other potential chords join opposite parts, which have no edges. Its length is between 4 and 4H, a contradiction.

Thus there is one minimal common upper bound. It is below every common upper bound, because in the finite set of common upper bounds below any specified one there is a minimal member. This proves the lemma.

**Online consequence.** Consider concepts that label a vertex 1 exactly when it is reached by a specified target vertex. A deterministic improper online learner makes at most H mistakes. It predicts zero until its first positive input, then maintains the join J of all positive inputs seen so far and predicts 1 exactly below J. The true target is a common upper bound, so the join exists. There are no false positives. A mistaken positive strictly raises J. Including the first positive, at most H such increases fit in a chain. Hence the class has LD at most H. Reversing all arrows gives the analogous conclusion for concepts indexed by bottom vertices.

Apply this to [2611.39890v2, Section 6.3](https://arxiv.org/pdf/2611.39890v2#page=23). The final graph has levels 0 through m, and the proof excludes induced cycles of length 4 through 6(m+1). Thus H<=m+1 and

    LD(H'_m)<=m+1.

This holds for every finite graph produced by that construction, independently of the field size or number of chambers. For the sequence satisfying its [Theorem 1.2 lower bound](https://arxiv.org/pdf/2611.39890v2#page=26), the known general private upper bound therefore gives

    SC(H'_m)=Theta(m log m)

in the reference setting, with improper learners allowed. The addition/deletion to replacement conversion and the delta=n^(-1.1) fixed-point calculation are the ones stated in proof.md Section 6. Combining the same two bounds also gives LD(H'_m)=Theta(m), though the exact value is not asserted.

The v1 graph has H<=m and the same argument with arrows reversed bounds its LD by m. No claim here strengthens the cardinality lower bound: the size still has to be reduced as a function of m.

The [finite supplement](artifacts/join_check.py) checks every graph on up to six ordered vertices whose undirected graph is chordal, orienting all edges by the order. Counts of chordal graphs are 1,2,8,61,822,18154. It verifies unique least common upper bounds for every pair to which the lemma applies. An [independent program](artifacts/join_cycles.py) uses explicit induced-cycle enumeration and DFS reachability, instead of simplicial peeling and ordered transitive closure; the delivered command runs and compares both. These are supplements; the preceding four-path argument proves the general lemma without computation.

## Replay the finite supplement

Use this argument list from the repository root.

```json
["python3","artifacts/join_check.py"]
```

Expected stdout includes JOIN_CHECK_OK. This is the finite supplement in its stated scope, not an experimental verification of the all-parameter mathematical or privacy proof. The [archived results](artifacts/readback-result.json.md) refer to the original file layout.
