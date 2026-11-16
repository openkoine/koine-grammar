---
handle: c296d15a-a9e2-4117-845b-0f4b63b15648
id: R-7
kind: rule
status: settled
enforcement: human
relates:
  - {to: I-2, as: derives-from}
  - {to: D-1, as: derives-from}
  - {to: R-11, as: peer}
  - {to: P-1, as: derives-from}
  - {to: D-11, as: derives-from}
  - {to: I-1, as: derives-from}
---

# R-7 — Graph-local retrieval

Working context is bounded by graph locality, not by lexicon size. The lexicon may — and will — outgrow a single window; a matter therefore imports its relevant subgraph (the entries it touches plus their neighborhood, P-1), never the whole lexicon. Thinness is preserved at retrieval by the traversal, rather than by capping what the corpus may hold.
