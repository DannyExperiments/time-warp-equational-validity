# Q3564: Equational validity for time warps is coNP-complete

## Exact scope and source

**Theorem.** Given two finite syntax trees over pointwise meet and join, composition, the identity, and time-warp involution, it is coNP-complete (under polynomial-time many-one reductions) to decide whether they define the same warp under all variable assignments. No claim is made about succinct inputs with shared subtrees or arbitrary additional operation symbols.

Sam van Gool, Adrien Guatto, George Metcalfe, and Simon Santschi, *Deciding Equations in the Time Warp Algebra*, LMCS 20(1), paper 8 (2024), [§5, printed p. 8:18, PDF p. 18](https://lmcs.episciences.org/12948/pdf#page=18), “Computational complexity”:

> Tight complexity bounds have yet to be determined, however.

The immediately preceding sentences give an exponential upper bound and an involution-free coNP lower bound. We prove the upper bound for the signature including involution. See also the [latest author version v4](https://arxiv.org/html/2302.04668v4#S5) and the [pinned Q3564 statement](https://github.com/10m-u/open-problems-catalog/blob/ca8d4d44ba3db527f19f28928c240168f545ecfe/problems/mathematics/logic-foundations-set-theory-part-2.md#q3564).

## 1. Distinguish two ways of reaching infinity

Use C = ℕ ∪ {ω} with 0 ∈ ℕ. A warp is equivalently a monotone f:C→C with f(0)=0 and f(ω)=supₙ<ω f(n). Indeed the empty join and the unbounded subsets of ℕ give precisely the extra conditions beyond monotonicity. Its involution is f′(a)=sup{b ∈ C : f(b)<a}, with empty supremum zero. For a>0 this is the predecessor of the first finite input reaching a, or ω if there is no finite crossing. The latter includes the case when the first crossing is at ω itself. This agrees with the source's Lemma 2.3 and Proposition 2.7.

Enlarge the comparison chain to D = ℕ ∪ {λ,ω} with n<λ<ω for every finite n. For f a warp write f̂ for its extension, agreeing with f on C. The finite-input sequence of f is of exactly one type:
* Bounded finite: it is eventually constant at some L ∈ ℕ; f̂(λ)=L and f̂(ω)=L.
* Unbounded finite: it is finite at every finite input and unbounded there; f̂(λ)=λ and f̂(ω)=ω.
* Eventually ω: it first reaches ω at a positive finite input; f̂(λ)=ω and f̂(ω)=ω.

Each f̂ is monotone. Extension commutes with identity (on D), composition, meet and join. Only the input λ needs a check. For composition f∘g, if g is eventually constant at c ∈ C on the naturals, the finite-input composition is eventually f(c). Otherwise g takes cofinally many finite values along its finite inputs, so the type and eventual value of the composition are those of f. For meet and join, the minimum and maximum respectively of the two extended tail values give the tail value of the combination: if both are unbounded finite, both the minimum and maximum are unbounded finite; if both are eventually constant in C their combination is eventually constant; if one is unbounded finite and the other is eventually constant, the two tails are eventually ordered like their λ-values.

## 2. One threshold query through an involution

Use a high query H(t,a,b) for t̂(a)≥b and a low query L(t,a,b) for t̂(a)<b. These are complements. For t=f′ and b=0, the high query is true and the low query false. Otherwise H(f′,a,b) is equivalent to L(f,x,y) for the pair (x,y) in the following table, so L(f′,a,b) is equivalent to H(f,x,y).

| a | 0<b<λ | b=λ | b=ω |
|---|---|---|---|
| finite | (b,a) | (ω,a) | (ω,a) |
| λ | (b,ω) | (λ,ω) | (ω,ω) |
| ω | (b,ω) | (λ,ω) | (λ,ω) |

For b finite positive and a∈C, the initial segment {v∈C:f(v)<a} has supremum ≥b exactly when it contains b: if it omits b it is bounded by b−1. For a=λ and b finite positive, (f′)̂(λ)≥b iff f′(n)≥b at some finite n, which by that equivalence means f(b)<ω. For finite a, f′(a) is either finite or ω; it is ω iff f(ω)<a. For a>0 this follows because if every f(n)<a, all f(n) are bounded by a−1, and if any reaches a, its first crossing has finite predecessor. At a=0 the test gives false on both sides. At input ω, f′(ω)=ω iff the finite inputs of f never hit ω, exactly f̂(λ)<ω.

It remains to check a=λ and b∈{λ,ω}. If f is eventually finite constant at L, then f′(n)=ω for n>L, and (f′)̂(λ)=ω. If f is unbounded finite, every f′(n) is finite for finite n, and for any finite k, taking n>f(k) forces f′(n)≥k. Hence (f′)̂(λ)=λ. Finally, if f first hits ω at r∈ℕ, necessarily r≥1, then for finite n>f(r−1) the first crossing of n is at r, and f′(n)=r−1. Thus the λ-value for f′ is finite. This proves both remaining cells.

## 3. Counterexample certificates on the original syntax trees

If two warps differ, they differ at a finite input, since each ω-value is the supremum of its finite-input sequence. At such an input their unequal outputs admit a positive finite separating threshold b (one can take the smaller output plus 1). The certificate guesses the finite input and threshold and which tree is high versus low. It uses the following local rules on D.

* Identity tests the comparison directly. A variable leaf supplies its exact value at the requested input; check the sign and collect the input/output pair in the variable's table.
* Meet at the high sign and join at the low sign send the same request to both children. The other two cases permit a choice of either child, since they are disjunctions.
* For f∘g at a high query (a,b), guess z∈D and request ĝ(a)≥z and f̂(z)≥b. For a low query, guess z and request ĝ(a)≤z and f̂(z)<b. In both cases any successful pair is sufficient by monotonicity; when the parent comparison holds z=ĝ(a) works. Encode the weak upper bound ĝ(a)≤z by a low query at z+1 if z is finite, a low query at ω if z=λ, or no g-query if z=ω. This is valid since λ has immediate successor ω in D.
* Involution uses the preceding table and swaps the sign, except for the direct answer at threshold zero.

Every step is sufficient under a fixed common valuation, and every true query admits the specified successful child requests. Thus once leaf observations are jointly realizable, induction on visited subtrees proves soundness. Under any actual counterexample a full choice of successful local steps is possible. A syntax occurrence receives at most one request, though different occurrences of the same variable may receive different requests. There are O(m) requests, guesses and observations in total for m input nodes.

## 4. Realize all variable tables simultaneously, and compress

For each queried variable, the certificate chooses one of the three tail types of §1, with a finite L in the first case. Append the appropriate pair of samples at λ and ω and the sample (0,0). Reject if a finite input has output λ, or the combined partial table fails to be monotone, with equal inputs required to agree.

These are the only realizability conditions. For inputs through the largest prescribed finite input, use the value of the largest prescribed finite input not exceeding the current input (there is one at 0). In the bounded finite case keep value L thereafter; all prescribed outputs are ≤L. In the unbounded finite case no prescribed finite output can be ω because all are ≤λ and are not λ; start increasing by one per input after the last prescribed finite sample. In the eventual-ω case set the tail to ω after the last prescribed finite sample. These constructions agree with the table, including when a prescribed finite sample already reaches ω. Give f(ω) its prescribed supremum; the three choices guarantee that it is the actual supremum. Thus the extension of each constructed warp gives exactly the samples at λ and ω. Unqueried variables can be assigned identity. One table per variable suffices across both trees.

An actual counterexample gives a trace with the right comparisons, tail types and successor constraints, but possibly large natural numbers. Include 0 and every finite number mentioned anywhere in that trace: the root and intermediate arguments and thresholds, guesses for exact outputs, the finite tail values, and both members of every tested finite successor pair. Replace all these numbers by their ranks in the sorted distinct list, starting at 0; leave λ and ω fixed. Every recorded comparison/equality is preserved. Every successor pair mentioned remains adjacent since there was no integer strictly between its two members to begin with. All direct checks (including zero and finite/infinite sorts), the involution table and the variable test therefore still pass. This compresses each natural number to O(log(m+1)) bits, since there are O(m) of them. This is compression of observations, not a claim that the new valuation is a global conjugation or that there is a finite model. By the realization argument, successful compressed certificates are still certificates for actual warps. Verification is polynomial (even a quadratic pairwise monotonicity check suffices). Inequational and equational nonvalidity are in NP.

## 5. Hardness

Here is a direct reduction from CNF-UNSAT. Use a nonempty list of variables and nonempty clauses; degenerate instances can be mapped to fixed instances or avoided by using 3-CNF. Introduce warp variables Xᵢ and Yᵢ for the two literals of each Boolean variable. Let P be the meet of the join of literals in each clause and of Xᵢ∨Yᵢ for every i. Let Q be the join of Xᵢ∧Yᵢ over i. Output P∧Q=P as two syntax trees, with at most a constant-factor duplication of the formula.

If P∧Q=P fails, at some input a and some threshold b, P(a)≥b>Q(a). Exactly one of Xᵢ(a),Yᵢ(a) is ≥b for each i, and every original clause has a literal ≥b. This is a satisfying Boolean assignment. Conversely a satisfying assignment can be implemented by setting the true literal warp to identity and the false literal warp to zero, then taking a=b=1. Therefore the output equation is valid precisely in the UNSAT case. Combine this lower bound with §4.

## Prior-result boundaries (checked 2026-11-29)

* [LMCS final paper](https://lmcs.episciences.org/12948) and [latest arXiv v4](https://arxiv.org/abs/2302.04668v4): Proposition 2.7 already supplies point-value involution formulas and §§3–4 already use finite observations and arithmetic. Their algorithm first expands by a distributive normal form and saturates diagram samples; they explicitly leave the tight bound open. The signed-threshold calculus and single-query treatment of the nonattained infinite tail are the extra steps that give a size bound on the input trees themselves.
* [Colacito–Galatos–Metcalfe–Santschi (2022)](https://arxiv.org/abs/2103.00146) already provides the coNP-complete theory of distributive lattice-ordered monoids, relevant to the lower bound. An upper bound for that reduct does not handle terms with involution.
* [Galatos–Gallardo (2026), weakening relations](https://digitalcommons.du.edu/math_faculty/62/) gives the time-warp isomorphism as part of a decidability result for a broader family. Neither that statement nor the isomorphism alone gives the polynomial size of counterexample certificates. Latest exact complexity searches, including under the weakening-relation description, did not locate a matching upper bound. This is a targeted check, not a certification of priority.
