---
handle: e5f80371-0d7b-473c-bb60-47774ef62c68
id: R-21
kind: rule
status: settled
enforcement: gap
relates:
  - {to: R-7, as: peer}
  - {to: P-1, as: derives-from}
  - {to: D-3, as: derives-from}
  - {to: D-11, as: derives-from}
---

# R-21 — Assembly record

A reported assembly carries the seed set and degree that produced it (P-1), and the judgment of whether it was sufficient. Degree and seed count both move the pulled set by a wide margin, so a ratio reported without them names no particular assembly. Sufficiency is the second half: an assembly that pulls little and omits what the work needed is a failure, and reported alone the ratio would score it a success. A blocking dependency discovered mid-task is an insufficiency event, recorded with a diagnosis. The sufficiency judgment sits above the verification ceiling (D-3) — a tool records what was pulled, not whether it was enough.
