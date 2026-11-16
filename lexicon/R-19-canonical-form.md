---
handle: 80424614-7f18-496c-ba45-01ca3e081dc5
id: R-19
kind: rule
status: settled
enforcement: mechanical
relates:
  - {to: R-7, as: derives-from}
  - {to: R-3, as: peer}
  - {to: D-6, as: derives-from}
  - {to: I-2, as: derives-from}
  - {to: D-16, as: derives-from}
  - {to: I-1, as: derives-from}
---

# R-19 — Canonical form

Storage is of two classes, canonical and derived. The canonical form is one entry per document, prose plus a structured header, searchable and diffable by a human with no tooling, anchored by permanent address. It is the only form that is authored, ratified, verified, sealed, or hashed, since ratification, verification, and the close gate all operate on diffs of it. Every other store of corpus content — an index, an assembled or rendered view, a database, any cache kept for speed or convenience — is derived: rebuilt from the canonical form by a deterministic, inspectable transform, drift-checked against it, never hand-authored, and never authoritative. A derived form that disagrees with the canonical form is stale and is rebuilt, never reconciled by editing. A backend that holds only derived forms conforms iff the canonical form is losslessly recoverable from it. A spent entry keeps its document, marked (R-3); documents are never deleted.
