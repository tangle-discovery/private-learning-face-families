---
kind: check
review_pdf_sources: [{"url":"https://arxiv.org/pdf/2611.39890v1","page":11,"sha256":"9678fbe1dae61dc92e281fb7cc989de76ce1203dd218c561c38cc77a49331340"},{"url":"https://arxiv.org/pdf/2611.39890v1","page":14,"sha256":"9678fbe1dae61dc92e281fb7cc989de76ce1203dd218c561c38cc77a49331340"},{"url":"https://arxiv.org/pdf/2610.23160","page":3,"sha256":"8a318523404d824834a9d9aa7ac6b9018d374df1def5190eb89068455a3e596e"}]
---
# Control calculation for the specified v1 route

This is an audit of the existing argument, not a new lower bound. Version 2 uses a different Section 6, so the equation numbers here always mean [2611.39890v1](https://arxiv.org/pdf/2611.39890v1#page=11).

The test-tree construction uses Lambda=6m. Joining at most Lambda pieces, each omitting an opposite endpoint color, bounds every s-color test by Lambda^(s-1) vertices. Thus C=(6m)^(m-1). Counting rooted tree shapes and colorings gives at most W=(4m)^(C+1) tests. Appendix A supplies a finite p-group with |G|<=p^W and nilpotence class at most C, and excludes induced coset cycles of lengths 4 through 6m. The six-gallery argument uses this exclusion to bound VC by two.

The path test bounds incidence density by m/p. Its count phi(u a_m^t ... a_1^t) is monic of degree m in t; at most m values vanish. Uniform translation then gives Pr[phi=0]<=m/p, which upper bounds the incidence probability. This also proves realizability of the chamber populations: a top sampled from g P_i descends through g P_i to g P_1. The uniform-top component carries the true label, so both mixture branches are realizable.

Equation (7) is used twice, on different kinds of pairs. First, P_i and P_m generate G, and the predictor is constant on P_m-cosets. Conditional expectations onto P_i give ||f_i-b||_2<=xi ||f-b||_2. Chebyshev bounds the density of chambers on which a fixed predictor is accurate by 2 xi^2. Second, <H_1,...,H_(j-1)> and H_j generate their union subgroup. Within its occupied coset, the covariance inequality gives gamma_j>=theta gamma_(j-1)-xi. Iteration at theta=m^(-4)<=1/2 yields density at least theta^m-2xi for a nonempty set dense in every panel it meets. Taking xi much smaller than theta^m forces the peeling assignment (8), charging fewer than theta p chambers to any rank-j panel.

The chosen prime lies between p0 and 2p0, where

    p0=(100m)^(10m*2^C).

Hence the angle in (7) satisfies

    xi=2*p^(-1/2^(C-1)) <=2*(100m)^(-20m).

This is small enough for theta^m-2xi>2xi^2 at large m. The universal nilpotent-group angle bound is the part forcing an exponential in C in log p in v1. Version 2 avoids that bound, but retains a similarly large test-group exponent W.

For the privacy step, write tau=1/(2(m-1))+m/p. Changing the chamber within a rank-j panel changes only one of the positive-mixture ranks and a sparse part of the uniform-top labels, so TV(P_g,P_g')<=tau. For a replacement-(1,delta)-DP algorithm and product populations at total variation distance tau, changing one marginal raises an event probability t by at most

    t -> (1+(e-1)tau)*t + tau*delta.

This follows from max Phi-min Phi<=(e-1)min Phi+delta and the definition of total variation. Iterating n times gives multiplication mu=(1+(e-1)tau)^n and additive slack delta*(mu-1)/(e-1). Averaging the fixed events associated with the rank assignment (8) gives equation (9):

    0.90 <=m*mu*theta + m*delta*(mu-1)/(e-1).

For delta<=1/n, the case n<=m/8 contradicts this inequality at large m, using m tau ->1/2. Thus n=Omega(m). At delta=n^(-1.1), this first bound implies m delta=O(m^(-0.1)); (9) then forces mu=Omega(m^0.1) and n=Omega(m log m). The privacy arithmetic concerns improper learners and replacement adjacency, not pure DP.

Finally, equation (6) gives p<=|H'_m|<=p^W. Directly,

    log p=Theta(m*2^C*log m),
    log log p=C+O(log m+log log m)=Theta(C),
    log W=(C+1)log(4m)=Theta(C log m),
    log log p <=log log|H'_m|<=log log p+log W.

Taking one more logarithm yields log log log|H'_m|=Theta(log C)=Theta(m log m). Neither the induced-cycle argument nor the nilpotence-class bound alone gives a replacement object with C polynomial in m. That missing construction remains an obstruction, not an established possibility.

For orientation, the general O(d log d) private upper bound implies the following necessary condition for any S1 witness: d=Omega(l/log l), where l=log|C|. This follows by combining a constant-times-l lower bound with SC<=K d log(d+1) and d<=l. It is only a necessary condition, and does not supply the missing hard small class.

## Necessary Littlestone scales for all three targets

Here is the same arithmetic for the weaker targets. In the reference setting there is an absolute K with SC(C)<=K*d*log(d+1), d=LD(C)>=1. If SC(C)>T>=2, then d=Omega(T/log(T+1)): either d>=T already, or log(d+1)<=log(T+1) and the assertion follows directly. Constants depend only on K.

Writing l=log|C| and v=max(VC(C),2), S1 therefore needs d=Omega(l/log(l+1)); S2 needs d=Omega(sqrt(v*l)/log(v*l+1)); S3 needs

    d=Omega(2^sqrt((log v)(log l))/sqrt((log v)(log l))).

These are necessary conditions, not upper bounds that refute any target. Also S3 itself forces SC to be superpolynomial in v along an admissible sequence, since log SC/log v>sqrt(log l/log v) and log l/log v tends to infinity. Thus a merely fixed polynomial separation in growing VC cannot settle S3. The dual-interval candidate in candidate.md meets the structural dimension requirements, but its needed private lower bound is unproved.
