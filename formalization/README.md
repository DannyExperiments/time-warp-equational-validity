# Partial Lean formalization

`Thresholds.lean` models the ordered labels `finite n`, `lambda`, and `omega`. It proves both signed composition rules, the finite successor and lambda upper-bound encodings, the finite threshold equivalence from a first positive crossing, and preservation of successor adjacency for ranks counted over distinct labels.

Run `lake build` in this directory with the pinned Lean 4.30.0 toolchain. Running `lean -DwarningAsError=true Thresholds.lean` prints the standard axioms used by the six lemmas.

The manuscript supplies warp extension and table realization, the remaining involution cases, compression soundness at the whole-trace level, and the complexity reduction.
