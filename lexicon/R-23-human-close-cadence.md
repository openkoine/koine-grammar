---
handle: 587312be-db18-4f5d-aa03-1c4d39371210
id: R-23
kind: rule
status: settled
enforcement: human
relates:
  - {to: R-2, as: derives-from}
  - {to: R-5, as: peer}
  - {to: D-13, as: derives-from}
  - {to: D-18, as: derives-from}
  - {to: D-10, as: derives-from}
---

# R-23 — Human close cadence

A human seat, one person or several, has no compaction boundary to force the close gate, so it supplies its own trigger: a session cadence the owner of record sets, plus a standing last-call step, stand in for compaction. At each close it walks the close gate — changed state to disk, drift routed, undeliberated matter parked, dissent carried, open questions left as open matters — and reports stragglers or clean. The best mechanism in the system fires on a schedule rather than never.
