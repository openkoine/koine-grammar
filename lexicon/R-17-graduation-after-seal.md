---
handle: 48364f63-466e-4d6e-9f16-408b370aa923
id: R-17
kind: rule
status: settled
enforcement: mechanical
relates:
  - {to: D-18, as: derives-from}
  - {to: R-4, as: peer}
  - {to: R-1, as: peer}
---

# R-17 — Graduation after seal

From the Generation 0 seal (D-18), every entry entering the lexicon carries graduation provenance: its approver, any proposer and reviewer that sat (D-13), and the matter it graduated from carried as origin. Generation 0 entries carry theirs by the seal manifest alone. Lint reads the seal manifest and rejects any settled entry outside it that carries no approver; whether the named approver actually judged sits above the ceiling (D-3).
