---
handle: 1705531e-67b1-40c0-b31a-5ebb65cc5eba
id: R-13
kind: rule
status: settled
enforcement: human
relates:
  - {to: R-5, as: peer}
  - {to: R-2, as: peer}
---

# R-13 — Matter branching

A matter that fans out is decomposed before any part is addressed — at open, or at the moment a prerequisite is discovered mid-task: name every sub-matter, order by dependency, address one per commit. The set commits separately and merges as one unit; an open branch with commits on it is a visible incomplete transaction the next reader must finish or abort on purpose. Atomic visibility, not rollback.
