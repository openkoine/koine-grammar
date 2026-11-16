---
handle: 5b3bbe2c-9019-4c57-9998-ba9d58af4562
id: D-4
kind: distinction
status: settled
relates:
  - {to: D-5, as: peer}
  - {to: D-6, as: peer}
  - {to: I-1, as: derives-from}
---

# D-4 — Entry

The atomic unit is the entry — a graph node: handle, address, kind, statement, status, enforcement (rules), predicate (conditionals and empiricals), observation (settled empiricals), approver of record, relates, rationale. The statement is the machine surface; the rationale is a pointer, never inlined. Generation 0 entries carry their approver by the seal manifest (D-18); every later entry carries its own, with any proposer and reviewer it graduated under (R-17).
