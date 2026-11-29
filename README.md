# Equational validity for the time-warp algebra is coNP-complete

<!-- verification-workflow-badges -->
[![Repository verification](https://github.com/DannyExperiments/time-warp-equational-validity/actions/workflows/verify.yml/badge.svg)](https://github.com/DannyExperiments/time-warp-equational-validity/actions/workflows/verify.yml) [![Finite diagnostic](https://github.com/DannyExperiments/time-warp-equational-validity/actions/workflows/diagnostics.yml/badge.svg)](https://github.com/DannyExperiments/time-warp-equational-validity/actions/workflows/diagnostics.yml) [![Partial Lean check](https://github.com/DannyExperiments/time-warp-equational-validity/actions/workflows/lean.yml/badge.svg)](https://github.com/DannyExperiments/time-warp-equational-validity/actions/workflows/lean.yml) [![PDF build](https://github.com/DannyExperiments/time-warp-equational-validity/actions/workflows/pdf.yml/badge.svg)](https://github.com/DannyExperiments/time-warp-equational-validity/actions/workflows/pdf.yml)
[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.24649930.svg)](https://doi.org/10.5281/zenodo.24649930)
<!-- /verification-workflow-badges -->

Given two syntax trees built from meet, join, composition, identity and involution, deciding whether they agree under all time-warp assignments is coNP-complete. Section 5 of the original paper gave an exponential upper bound and recorded coNP-hardness for the involution-free signature. The upper bound here includes involution and works directly on the input trees. [Original question](https://lmcs.episciences.org/12948/pdf#page=18)

[Manuscript PDF](paper/main.pdf) · [Full proof](proof/PROOF.md) · [Worked interactive guide](figures/explore.html) · [Reproduce the checks](REPRODUCIBILITY.md)

## Proof idea

For distinct evaluations, a positive finite threshold separates their values at some finite input. The certificate passes one signed comparison down each visited term occurrence. A comparison label λ records a tail that remains finite and grows without bound. Keeping λ below ω lets the comparison rules distinguish that behavior from actually reaching ω. The verifier jointly realizes the observations for each variable, and rank compression keeps all finite data polynomial in the original input size. A direct reduction from CNF unsatisfiability provides the lower bound.

## Worked example

To separate `(f ∘ g)′` from identity, evaluate at 5 and ask whether each value is at least 3. Take both `f` and `g` to send 0 to 0 and positive finite `n` to `n+1), with unbounded finite tails. The composite first reaches 5 at input 3, so its involution sends 5 to 2 and identity sends 5 to 5. The certificate checks `g(3) = 4` and `f(4) = 5`, then replaces the finite labels 0, 3, 4, 5 by 0, 1, 2, 3.

![Worked comparison trace with involution, composition, and rank compression](figures/guide.gif)

## Evidence and scope

- The [mathematical review](audits/MATHEMATICS.md) checked the tail cases, local comparisons, monotone completion, compression and reduction. The [literature review](audits/PRIORITY.md) records the relevant known results and its search scope.
- [Lean](formalization/) checks six supporting statements about the threshold rules and rank compression. The manuscript proves the general result.
- The replay recorded 504,504 exact table comparisons and 10,000 rank diagnostics. These are finite checks.
- The input model is ordinary syntax trees in the named signature. Complexity for succinct shared-subtree inputs is outside the theorem's scope.

This release addresses Q3564. See [status](STATUS.md), [citation](CITATION.cff) and [AI disclosure](AI_DISCLOSURE.md).

<!-- rotating-coordinate-model -->

## Rotating coordinate model

![Three tails at the extra comparison point, rotating orthographic view](figures/rotate.gif)

[Open the interactive 3D model](figures/rotate.html). Drag to rotate, or use the keyboard controls. Select a plotted point to inspect its coordinates.

<!-- /rotating-coordinate-model -->
