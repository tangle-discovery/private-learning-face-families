---
kind: claim
evidence_artifacts:
  - artifacts/dual_intervals.py
  - artifacts/dual_intervals_independent.py
  - artifacts/dual_intervals_check.py
rerun_command: ["python3","artifacts/dual_intervals_check.py"]
rerun_expect: "DUAL_INTERVAL_CHECKS_PASS"
---

# A structurally eligible candidate, with privacy hardness unproved

S3 permits VC dimension to grow. This suggests testing point-indexed membership in unions of intervals, rather than insisting on VC exactly two. This page proves only elementary invariants and a conditional implication. It proves no new private lower bound and does not improve the run's component rung.

For integers N>=2 and k>=1, let X_(k,N) consist of all subsets of {0,...,N-1} that are unions of at most k intervals. Let C_(k,N)={c_t:0<=t<N}, where c_t(S)=1 exactly when t belongs to S. This is a finite binary class. The singleton queries distinguish all targets, so |C_(k,N)|=N exactly. Its domain size is

    |X_(k,N)|=sum_(j=0)^min(k,ceil(N/2)) binom(N+1,2j).

Each nonempty subset with j runs has a unique ordered list of 2j endpoints in the N+1 gaps, proving the count.

The Littlestone dimension is exactly floor(log N). The cardinality bound gives the upper bound. For the lower bound restrict to 2^floor(log N) target positions and bisect their ordered list repeatedly with prefix-interval queries. The same tree realizes every path of the required depth.

If d queries are shattered, then as t moves from left to right the d-bit trace changes at most 2kd times. Hence

    2^d <= 2kd+1.                                   (I)

For d>=4, 2^d<=2kd+1<=4kd and log d<=d/2 imply d<=2 log(4k)<=4 log(2k). The same bound holds trivially for d<4. Thus VC(C_(k,N))<=4 log(2k).

Conversely, if d=floor(log k)+1 and N>=2^d, place all d-bit strings in binary order on the first 2^d target positions. For each bit use the query set of positions at which it equals one, taking it to be zero on the remaining positions. Each such query has at most 2^(d-1)<=k runs. All 2^d traces occur. Therefore VC(C_(k,N))>=floor(log k)+1 under this size assumption.

In particular, for k>=2 take N=2^k. Then

    log |C_(k,2^k)|=k,
    floor(log k)+1 <= VC(C_(k,2^k)) <=4 log(2k),
    LD(C_(k,2^k))=k.

The logarithmic class size is superpolynomial in VC, and LD is maximal. A lower bound SC(C_(k,2^k))>=k^eta for any fixed eta>0 in the reference setting would prove S3: the square of log SC would be at least eta^2(log k)^2, whereas (log v)(log log |C|)=O(log log k*log k). No such lower bound is established here. In particular, a pure-DP lower bound would not meet this condition, and properness cannot be assumed.

The finite checks agree on the following (N,k,VC,LD): (4,1,2,2), (8,1,2,3), (8,2,3,3), (16,1,2,4), (16,2,4,4). The [first program](artifacts/dual_intervals.py) enumerates bitstrings by run count, searches static shattering by simultaneous trace-partition refinement, and computes LD with the exact adaptive version-space recurrence. The [independent program](artifacts/dual_intervals_independent.py) constructs queries from interval endpoints, certifies the domain count, uses an independently found Hamiltonian Gray path as the static shattering witness together with (I), and verifies an explicit ordered threshold tree with the cardinality upper bound. The [combined rerun](artifacts/dual_intervals_check.py) compares every listed invariant and prints DUAL_INTERVAL_CHECKS_PASS.

These calculations identify the precise remaining problem; they do not exclude an efficient improper private learner for this candidate. Standard composition bounds and the ordered structure may make this family easy. Private learning complexity is not generally preserved by taking dual classes, so hardness of ordinary k-interval classifiers does not supply the missing bound.

## Replay the finite supplement

Use this argument list from the repository root.

```json
["python3","artifacts/dual_intervals_check.py"]
```

Expected stdout includes DUAL_INTERVAL_CHECKS_PASS. This is the finite supplement in its stated scope, not an experimental verification of the all-parameter mathematical or privacy proof. The [archived results](artifacts/readback-result.json.md) refer to the original file layout.
