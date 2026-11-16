---
handle: ef43651b-92aa-49d5-b135-9b3ebb2be90a
id: R-1
kind: rule
status: settled
enforcement: detectable
relates:
  - {to: R-6, as: peer}
  - {to: D-12, as: derives-from}
  - {to: I-3, as: derives-from}
  - {to: D-13, as: derives-from}
  - {to: I-4, as: derives-from}
---

# R-1 — No self-grading

No agent grades its own homework. Where an agent's work is verified, the verifier is not that agent: a human, or a session decorrelated from it (D-12). This binds governance too: no agent settles what it produced. A human who approves their own work exercises finality (I-3) and is not grading it.
