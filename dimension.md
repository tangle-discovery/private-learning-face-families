---
kind: claim
evidence_artifacts:
  - artifacts/lyndon_paths.py
  - artifacts/lyndon_matrices.py
  - artifacts/lyndon_check.py
rerun_command: ["python3","artifacts/lyndon_check.py"]
rerun_expect: "CENTRAL_DIMENSION_CHECKS_PASS"
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2611.39890v2","page":28,"sha256":"bcbfd8b4febe853a5c234ad61f8262e461b19fc311f1aaa8f093f3b767190843"},{"url":"https://arxiv.org/pdf/2611.39890v1","page":16,"sha256":"9678fbe1dae61dc92e281fb7cc989de76ce1203dd218c561c38cc77a49331340"}]
---

# The v2 group has exponentially many central directions

This is a size obstruction for the unchanged [v2 test group](https://arxiv.org/pdf/2611.39890v2#page=28), not a private sample lower bound or a refutation of S1. V2 allows every rooted colored tree for which every connected subtree using s colors has at most Lambda^(s-1) vertices. This is a larger test family than the legal-join family used in v1. The distinction is essential here.

Fix m>=4, Lambda>=4 with m dividing C=Lambda^(m-1), and a prime p. Let G be that v2 count group over F_p, and P_i its subgroup omitting color i. Put

    A=(m-2)!, B=C/m, T=(A-1)^(B-1).

Then the actual nilpotence class of G is exactly C, for every prime. Its final lower-central subgroup has at least T independent order-p directions, and

    |gamma_C(G)|>=p^T,   |G/P_i|>=p^T for every i.

For m>=5, T>=2^(C/8). In particular, for the published Lambda=100m, the true exponent in the group-size bound cannot be reduced to a polynomial in C or to exp(m^O(1)) merely by better accounting. These assertions concern the full group and full coset sets. They do not bound the top count of the pruned core in field-reduction.md and therefore do not settle R0.

## Many legal Lyndon paths

Use colors 0,...,m-1. There are A blocks of length m starting with 0, ending with 1, and listing every other color once in the middle. Order these blocks lexicographically, and call the least block a. Form a length-C word w by using a as the first block, followed by B-1 arbitrary blocks chosen from the other A-1 blocks. There are exactly T such words.

Every word is properly colored, including block boundaries 1 to 0. A connected subpath with a proper color support meets at most two consecutive blocks, because a full middle block would contain every color. Each color occurs at most once in each such block, so a subpath using s<m colors has at most 2s vertices. For s>=2 we have 2s<=4^(s-1)<=Lambda^(s-1). For s=1, proper coloring gives size one. Full-color subpaths have size at most C. Hence every such path, rooted at its first vertex, is a v2 test.

We use the suffix definition of a Lyndon word: a nonempty word is Lyndon when it is strictly lexicographically smaller than each of its proper nonempty suffixes. Every w just constructed is Lyndon. A suffix starting with a nonzero color is greater at its first letter. A suffix starting with 0 begins at a later block boundary, whose first block is strictly greater than a. This also makes the suffix greater than w.

## Triangular Lie polynomials, with the needed word facts proved

For a one-letter Lyndon word i, set L(i)=X_i. For a longer Lyndon word w choose its lexicographically least proper suffix v and write w=uv. Then u and v are Lyndon and u<v:

- Every proper suffix of v is a proper suffix of w and is strictly greater than v, by its minimality. Thus v is Lyndon.
- If a proper suffix s of u were no greater than u, compare uv with sv, a proper suffix of w. If s is not a prefix of u, the comparison contradicts that w is Lyndon. If u=st, cancellation of the common prefix s in uv<sv gives tv<v, contradicting the minimality of v since tv is another proper suffix of w. Thus u is Lyndon.
- Since uv<v, the prefix u is strictly less than v: u>=v would imply uv>v.

For Lyndon u<v, one has uv<vu. If neither is a prefix of the other this follows at their first difference; v cannot be a prefix of u since u<v. In the remaining case write v=u^k s with k maximal. The Lyndon inequality v<s and maximality show u<s at a first difference, so u^(k+1)s<u^k s u, as required. The case s empty would make v a proper power of u and violate v's Lyndon suffix inequality.

Define recursively

    L(w)=[L(u),L(v)]=L(u)L(v)-L(v)L(u).

Induction now shows that its lexicographically least associative monomial is w, with coefficient 1. Indeed the least monomials of the two products are uv and vu, and uv<vu. All monomials have degree |w|. Consequently, for distinct length-C Lyndon words sorted increasingly, the matrix of their L(w) coefficients on those words is upper triangular with diagonal 1 over every field.

## Passing from polynomials to the finite group

Replace each bracket in L(w) by the corresponding group commutator to obtain g_w in gamma_C of the free group, then map it into G. The usual formal expansion a_i->1+X_i shows that this commutator has no term below degree C and degree-C term L(w). This follows inductively from the identity that commutators of leading terms U,V of degrees r,s start with UV-VU in degree r+s.

There is no characteristic restriction. Work through degree C over F_p modulo the two-sided monomial ideal generated by the X_i^p. Then (1+X_i)^p=1 and the formal inverse equals (1+X_i)^(p-1), agreeing with the inverse of a_i in G. Every target word w is properly colored and therefore survives this monomial quotient. The coefficient on w in a positive word is its endpoint-rooted path count. Thus the path-count matrix of the g_w is the same upper triangular matrix with diagonal 1, reduced modulo p.

For completeness, the degree filtration used in [v1 Appendix A](https://arxiv.org/pdf/2611.39890v1#page=16) applies to the larger v2 family as well. Span the forest count functions of total size at most C, including the constant function, and filter by total size. Concatenation preserves this space, and right translation minus identity lowers the filtration by at least one. If U lowers by r and V by s, the commutator of 1+U and 1+V minus identity lowers by r+s, using

    [1+U,1+V]-1=(UV-VU)(1+U)^(-1)(1+V)^(-1).

The translation representation is faithful because the test functions separate group elements. Hence gamma_(C+1)(G)=1. Elements of gamma_C have zero counts on all tests of size less than C; their size-C counts add under multiplication, and these counts determine the element. Therefore gamma_C is an elementary abelian p-group.

Its elements g_w are independent: their T selected path coordinates form an invertible upper triangular matrix. This proves |gamma_C|>=p^T and also gamma_C nontrivial, so the actual nilpotence class is C.

Every size-C test uses all m colors, since a test on m-1 colors has size at most Lambda^(m-2)<C. Thus an element of gamma_C intersect P_i has zero counts on smaller tests and zero counts on all size-C tests (because it omits i). It is the identity. The map from gamma_C into G/P_i is injective, proving the coset-index lower bound.

For m>=5, A-1>=2^(m-3), by the base case m=5 and induction. Also B>=2, so

    log T=(B-1)log(A-1)>=(C/(2m))(m-3)>=C/5>=C/8.

This proves the exponential lower bound.

## What the accounting can and cannot improve

With Lambda=100m and W=(4m)^(C+1), we now have

    p^(2^(C/8)) <= |G/P_i| <= |G| <= p^W.

At the smaller prime of field-reduction.md, log log p=O(m log m), so the triple logarithms of the full group and full coset counts are both Theta(m log m). The number of independent top-degree directions alone is already exponential in C. Thus reducing the true size of the same full group to p^(m^O(1)) or p^(C^O(1)) is impossible.

The optimized chamber subset may use far fewer tops. No lower bound of this magnitude on that subset is proved here, and no statement about its private sample complexity follows from this dimension lemma alone.

The finite supplements use m=4, Lambda=4, C=64. The [word program](artifacts/lyndon_paths.py) enumerates all 65536 binary block sequences, finds 65280 primitive words and 4080 distinct Lyndon paths, checks each connected cyclic subpath for the ten selected words, and computes their formal coefficient matrix. The [independent matrix program](artifacts/lyndon_matrices.py) enumerates binary necklaces directly and evaluates homogeneous path matrices. Both return the same 10-by-10 upper triangular matrix with diagonal 1. The second also evaluates the actual recursively nested group commutators on the first three targets, over primes 2,3,5, obtaining I+E_(0,64) in all nine cases. The [combined rerun](artifacts/lyndon_check.py) returns CENTRAL_DIMENSION_CHECKS_PASS. These checks concern path legality and central coordinates only; they do not enumerate the full class or certify a private sample bound. The exponential all-parameter claim follows from the direct unique-minimum-block construction proved above.

## The smaller v1 test family also has a large true group exponent

This separate argument concerns v1's legal-join family and does not use the additional v2 tests. Let m>=4, Lambda>=3, K the largest odd integer at most Lambda, and R=K^(m-2)+1. In the v1 group,

    |G|>=p^(2^(K^(m-4))),   |G/P_i|>=p^(2^(K^(m-4))) for every i.

To prove this, refine the endpoint-path construction in nilpotence.md. On a color set S with distinguished a, construct paths starting and ending in a. Their common length is K^(|S|-1). For one color use its singleton. For two colors use the alternating path of length K. On three colors, the construction has two different choices of the omitted opposite color b: alternate K copies of the (S without b,a) and (S without a,b) paths. The resulting two paths are different, since their second letters differ. On s>=4 colors, fix b but independently choose one of the available paths in every one of the K pieces. Equal piece lengths let us recover each choice from the concatenation, so these choices are injective. Induction gives exactly 2^(K^(s-3)) different paths for s>=3 in this selected subfamily. Every join is legal: endpoint a is missing from the opposite piece, and endpoint b is missing from its opposite piece.

Apply this on m-1 colors and append a unique final color c, as a further legal join. There are T1=2^(K^(m-4)) distinct legal paths of length R. For each path w1...w_(R-1)c use the right-nested commutator

    [a_w1,[a_w2,...,[a_w(R-1),a_c]...]].

In its leading degree-R Lie polynomial, the only monomial ending in c is that path word, with coefficient one: choosing a right multiplication at any bracket permanently changes the final letter away from c. Thus the matrix on these T1 selected endpoint-rooted path coordinates is the identity. The all-characteristic monomial-quotient argument above applies, since the paths are properly colored. Endpoint rootings are well-defined on the v1 group by its equation (10): adjacent rootings sum to a product of the two smaller component counts, so induction recovers every rooting from the paper's chosen ones.

On gamma_R, every degree-R path count is an additive homomorphism to F_p, because all smaller test counts vanish. The displayed commutators therefore give a surjective homomorphism from gamma_R onto F_p^(T1). Every selected path uses all m colors, so this homomorphism vanishes on gamma_R intersect P_i. Its distinct values give distinct P_i-cosets, proving both cardinality lower bounds. Unlike the v2 argument, this does not say that gamma_R is central or that the actual nilpotence class equals R.

For Lambda=6m, Bernoulli's inequality gives

    K^(m-4)>=(5/6)*Lambda^(m-4)=(5/6)*C/Lambda^3,
    log_p |G| >=2^((5/6)*C/(6m)^3).

Thus in v1 as well, the actual size exponent is already exponential in C divided by a polynomial in m. Better counting cannot turn that unchanged group into the polynomial-size object sought in the question. This remains a statement about the full group and cosets; duplicate concepts or a selected chamber core must be analyzed separately.

The two delivered programs additionally generate the entire selected v1 path families at (m,Lambda,R)=(4,3,10),(5,3,28), finding respectively 2 and 8 independent directions and matching identity coefficient matrices. The second uses a stack and homogeneous matrix multiplication; the first uses recursive family products and formal coefficient recursion. These are finite supplements to the all-parameter induction.

## Replay the finite supplement

Use this argument list from the repository root.

```json
["python3","artifacts/lyndon_check.py"]
```

Expected stdout includes CENTRAL_DIMENSION_CHECKS_PASS. This is the finite supplement in its stated scope, not an experimental verification of the all-parameter mathematical or privacy proof. The [archived results](artifacts/readback-result.json.md) refer to the original file layout.
