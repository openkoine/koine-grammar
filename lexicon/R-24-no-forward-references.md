---
handle: 0e51064a-33c0-42ae-9520-cfb04879721c
id: R-24
kind: rule
status: settled
enforcement: mechanical
relates:
  - {to: I-2, as: derives-from}
  - {to: R-9, as: derives-from}
  - {to: D-5, as: derives-from}
---

# R-24 — No forward references

An edge lives on the entry that depends. No edge originates in an entry above its target's layer (I > D, P > R, E > L); peer binds within a layer only; derives-from runs upward or within a layer, never down, and never in a cycle. The supersession pair is the one reciprocal edge, because it records a dated act, not a dependency. Prose may cite any entry in any direction — a citation is a reading aid, not an edge, and creates no obligation on propagation. Nothing an entry depends on ever knows it: an invariant does not grow with its consequences, and traversal (P-1), reading edges undirected, reaches them from the root regardless.
