---
handle: cdc84e0c-5605-4148-bbba-ebd0a81f8b53
id: P-1
kind: parameter
status: settled
relates:
  - {to: I-2, as: derives-from}
---

# P-1 — Traversal

Context assembly is a breadth-first traversal from a seed set over relates edges read undirected. Degree is the traversal level: first-degree neighbors, then theirs, outward. Ties within a level break by address. Degree is chosen per task and recorded with the seeds (R-21); the corpus fixes the walk, not the depth.
