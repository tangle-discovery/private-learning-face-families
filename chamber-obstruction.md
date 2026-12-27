---
kind: claim
evidence_artifacts:
  - artifacts/chamber_tables.py
  - artifacts/chamber_graphs.py
  - artifacts/chamber_check.py
rerun_command: ["python3","artifacts/chamber_check.py"]
rerun_expect: "CHAMBER_PROJECTION_CHECKS_PASS"
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2304.05456","page":8,"sha256":"aa4547fb98265f65601ce9c0c615536969e7572e31199b717e70a09f03ee5730"},{"url":"https://arxiv.org/pdf/2611.39890v2","page":17,"sha256":"bcbfd8b4febe853a5c234ad61f8262e461b19fc311f1aaa8f093f3b767190843"}]
---

# Thick chamber cores cannot make this gallery route reach S3

This page proves a restriction on the gallery construction pattern, including selected chamber cores. It does not refute S3 for arbitrary concept classes. Its counting recurrence at thickness two is the familiar dual-systolic recurrence discussed by [Carmon and Yehudayoff](https://arxiv.org/pdf/2304.05456#page=8). We rederive a version for arbitrary minimum fiber size and for coordinate tables, so no assumption of exactly two chambers per panel, flagness, or a group action is needed. The application to the private-learning core closes a gap left by full-group size obstructions: a selected core itself must still have doubly exponentially many top vertices.

## Coordinate-table statement

Let r>=2 and let Omega be a nonempty finite subset of Y_1 x ... x Y_m. Assume:

1. For each tuple in Omega and every coordinate i, at least r tuples in Omega agree with it on all coordinates other than i.
2. For each distinct i,j, the bipartite graph with edges (x_i,x_j) appearing in the two-coordinate projection of Omega has no four-cycle.

Define integers

    F_1=r,
    F_(s+1)=F_s*(1+(r-1)F_s).

**Lemma.** For m>=2,

    |Omega|>=F_m,
    |projection_i(Omega)|>=1+(r-1)F_(m-1) for every i.

In particular,

    F_m>=r^(2^(m-1))*(r-1)^(2^(m-1)-1),
    |projection_i(Omega)|>2^(2^(m-2)).

**Proof.** For m=1 the fiber condition says |Omega|>=r. Proceed by induction on m. Fix a used value u in the final coordinate, and let Omega_u be the set of its other m-1 coordinates. All the required remaining-coordinate fibers still have size at least r. Every two-coordinate projection of Omega_u is a subgraph of the corresponding square-free projection of Omega, so it remains square-free. Thus |Omega_u|>=F_(m-1).

For each tuple a in Omega_u, the final-coordinate fiber contains at least r-1 values v different from u. No such v can be used for two different tuples a,b in Omega_u. If it were, choose a coordinate j where a_j!=b_j. The final-coordinate values u,v and the j-coordinate values a_j,b_j form a four-cycle in that two-coordinate projection. The choices of v for different a are therefore disjoint. It follows that the final projection has at least

    1+(r-1)|Omega_u|>=1+(r-1)F_(m-1)

values. Every used final-coordinate value has at least F_(m-1) tuples above it. Summing proves |Omega|>=F_m. Any coordinate may play the final role, proving the other projection bounds.

Finally F_(s+1)>=(r-1)F_s^2. Induction gives the displayed closed-form lower bound. Using r>=2 in the projection estimate gives a strict bound greater than 2^(2^(m-2)). QED.

The proof does not identify coordinate fibers with prescribed group panels. It is enough that each prescribed panel supplies r distinct coordinate alternatives while fixing all the other coordinates; the full coordinate fiber may be larger.

## The longer girth condition gives a stronger core bound

Suppose all two-coordinate projection graphs have girth greater than Lambda, and put q=floor(Lambda/4)>=1. Define

    T_1=r,
    T_(s+1)=B_q(T_s),
    B_q(d)=1+d(d-1)*sum_(j=0)^(q-1)(d-1)^(2j).

Every coordinate projection of an s-coordinate table then has at least T_s values. To prove this, fix a used value at one coordinate and apply induction to its link. Its degree in every other-coordinate projection is at least T_(s-1). Thus every two-coordinate projection has minimum degree at least d=T_(s-1).

In a bipartite graph of minimum degree d>=2 and girth greater than 4q, fix a vertex. The endpoints of all nonbacktracking paths from it of even lengths 0,2,...,2q are distinct: a repeated endpoint would give a cycle of length at most4q. Counting the paths gives at least

    1+sum_(j=1)^q d(d-1)^(2j-1)=B_q(d)

vertices in its own part. Starting in either part proves the recurrence. This argument only needs girth of the two-coordinate projection graphs, so it applies to every link and selected table as stated.

For q>=2 and r>=2, T_2>=2q+1. For d>=3, d-1>=sqrt(d), so B_q(d)>=(d-1)^(2q)>=d^q. Consequently, for m>=2,

    |projection_i(Omega)| >= (2q+1)^(q^(m-2)),
    log log |projection_i(Omega)|
       >= (m-2)log q+log log(2q+1).                    (G)

For the published Lambda=100m, q=25m. Thus every selected thick core actually has log log of its top count Omega(m log m), independently of the size of the original group or the selected prime. This stronger lower bound is compatible with the R2 target; it does not supply a matching construction. At q=1 the recurrence T_(s+1)=T_s(T_s-1)+1 agrees with the previous thickness-two bounds and the finite equality examples below.

## Consequence for any selected gallery core

Suppose an m-level graph has differently typed vertices at its levels and no induced four-cycle. Suppose it contains a finite nonempty collection of m-tuples, one vertex from each level, such that each tuple is a clique and each coordinate can be changed in at least two ways, retaining membership in the collection and fixing the other coordinates.

The table lemma applies to this collection. A four-cycle between two types would be induced in the full graph, since its potential diagonals have equal types and hence are absent. Consequently every level uses more than 2^(2^(m-2)) vertices.

In particular this applies to the nonempty Gamma' in field-reduction.md. Replace repeated group representatives by their distinct chamber tuples. A surviving panel provides at least two distinct choices of its changed coordinate; choosing a representative for any tuple proves the fiber property even if multiple representatives had the same tuple. The panel lower bound and the square-free [published coset graph](https://arxiv.org/pdf/2611.39890v2#page=17) give both hypotheses. No comparison between K(Gamma') and |G| is used.

Every Gamma' top vertex is retained as a distinct concept in the reachability class: its own top input distinguishes it from every other top. Thus the actual class size M after this pruning, not just the original group size, satisfies

    M>2^(2^(m-2)),
    log log M>m-2.                                      (C)

The same implication holds for any other gallery construction satisfying these stated table and distinct-top conditions.

For the constructions whose directed paths contain at most m+1 vertices and whose short-cycle condition gives the LD bound in graph-rank.md, the general private upper bound yields

    SC<=A*(m+1)*log(m+2)

at the reference setting, for an absolute A. This uses the self-consistent delta=n^(-1.1) conversion in proof.md. With v=max(VC,2), (C) gives

    (log SC)^2=O((log m)^2)<m-2<(log v)(log log M)

for all sufficiently large m. This is the opposite of S3. It is independent of how small a group, prime, or selected thick core can be made. The original gallery pattern must change if the aim is S3 rather than R1/R2.

This does not exclude R0, R1 or R2. The recurrence is compatible with an almost optimal core having log log M=Theta(m) or a polynomial in m. Such a construction, with the other privacy properties proved, would still advance the question substantially. No such sequence is constructed here. The best established rung remains a component below R0.

## Direct-neighbor classification cannot replace reachability

There is also a reason not to discard the longer forbidden cycles by replacing reachability with adjacency. Let an m-partite graph, m>=2, have no induced four-cycle and contain a nonempty table of m-cliques with every coordinate fiber of size at least two. Define c_u(v)=1 exactly when v=u or v is adjacent to u, with one concept for every used vertex u in the final part and domain the whole graph. Then

    m-1<=VC(C)<=LD(C)<=m.                              (A)

For the lower bound, fix a chamber (v_1,...,v_m). For any subset of its first m-1 vertices, change exactly the coordinates outside the subset, one at a time, keeping v_m fixed. The fiber property lets us make each changed value different from the original. Then change the final coordinate to some u!=v_m. The new tuple remains a chamber. Both u and v_m are adjacent to every new lower coordinate. If u were also adjacent to an old value v_i that was changed, then u,v_m and the two distinct values of coordinate i would make an induced four-cycle: both diagonals have equal types. Thus c_u labels exactly the chosen subset of v_1,...,v_(m-1) by one. These m-1 queries are shattered.

For the upper bound use a deterministic version-space learner that predicts one only on inputs labeled one by every remaining target. It makes only false-negative mistakes. If a positive top input occurs, the target is unique. If two nonadjacent distinct lower inputs occur positively, there is at most one common target top, by the forbidden induced four-cycle. In either case there are no further mistakes. Otherwise all distinct positive lower inputs form a clique, with at most one in each of the first m-1 types. Each false-negative mistake adds a new such input. There can be at most m-1 clique-preserving mistakes and one more mistake that determines the target. This proves LD<=m and (A).

Consequently the reference private upper bound is O(m log m), polynomial in VC for m>=2. In particular these direct-neighbor classes cannot supply S3 when log|C| is superpolynomial in VC, and they cannot supply the bounded-VC rungs with m tending to infinity. To see the first claim algebraically, SC<=O(v log(v+1)) gives log SC=O(log v), whereas superpolynomial class-size separation gives log log|C|/log v tending to infinity. The S3 inequality therefore eventually fails. This is a restriction on this specific adjacency class, not an upper bound for arbitrary classes on the same graph.

## Complete small checks and an equality table

The [bitmask-table program](artifacts/chamber_tables.py) and [independent neighborhood/clique program](artifacts/chamber_graphs.py) exhaust all nonempty two-coordinate tables on [q]^2 for (q,r)=(2,2),(3,2),(4,2),(4,3). The first checks all 2^(q^2)-1 masks directly. The second chooses every row neighborhood of size zero or at least r and rejects a pair of rows with two shared neighbors. Both check all nonempty column degrees. They find respectively 0,6,264,0 valid tables. The possible triples (number of tuples, used first values, used second values) are:

    (q,r)=(3,2): (6,3,3);
    (q,r)=(4,2): (6,3,3), (8,4,4), (9,4,4).

These exhaustions verify the m=2 bound on every case in their stated finite ranges.

They also independently certify equality at m=3,r=2, where F_3=42. Let the vertices be Z_21, colored by their residue modulo three, and use the triangles

    {t,t+1,t+5}, {t,t+4,t+5},  t in Z_21.

Sort each triangle by its colors to make a three-coordinate tuple. There are exactly 42 tuples and seven used values in each coordinate. Every two-coordinate projection has 21 edges and no four-cycle, and each occupied two-coordinate fiber has exactly two tuples. Thus both inequalities of the lemma are attained in this dimension. This is a finite combinatorial certificate, with no claim about a private PAC class or about priority of this small example.

One program obtains the tuples from the unit triangles of Z^2 modulo the lattice generated by (4,-1),(1,5), using x+4y modulo21. The other independently constructs the cyclic graph with differences ±1,±4,±5 and enumerates all 21-choose-3 vertex sets to find its triangles. It also checks all 21-choose-4 vertex sets for induced squares. The delivered programs agree on the complete 42-tuple list, not just its size. The [combined rerun](artifacts/chamber_check.py) returns CHAMBER_PROJECTION_CHECKS_PASS.

For the 42-chamber example the programs also independently construct this direct-neighbor binary class on all21 vertices and certify exact (|C|,VC,LD)=(7,2,2). One uses chamber-incidence bitmasks, labeling-pattern enumeration and a depth feasibility recursion. The other uses the cyclic graph directly, set partitions for VC and the minimax Littlestone recurrence. Cardinality seven excludes shattering three queries, so all possible shattered sizes are checked. No private lower bound follows from this finite member.

## Replay the finite supplement

Use this argument list from the repository root.

```json
["python3","artifacts/chamber_check.py"]
```

Expected stdout includes CHAMBER_PROJECTION_CHECKS_PASS. This is the finite supplement in its stated scope, not an experimental verification of the all-parameter mathematical or privacy proof. The [archived results](artifacts/readback-result.json.md) refer to the original file layout.
