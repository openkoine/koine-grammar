---
handle: 712ba29d-aa39-472f-b5fe-6b95c6e8ecf9
id: D-18
kind: distinction
status: settled
relates:
  - {to: D-15, as: peer}
  - {to: D-8, as: peer}
---

# D-18 — Generation

A generation is a cut of the corpus, indexed from zero. Generation 0 is the bootstrap layer: the initial commit, every entry in it admitted ex nihilo — entered as settled without proposer, reviewer, or decorrelated verification, because graduation runs on this layer and cannot verify what it runs on without regress (R-1). The exemption is not silent: the whole layer carries one human approver of record, named in the seal manifest. The seal is the initial commit itself, recorded on the generations surface (D-8) and carried as the generation's annotated tag on the seal commit. From the seal the exemption is off (R-17). Every generation from 1 up is fully graduated and instrumented; Generation 1 begins at the commit after the seal, and the seal is the first instrumented snapshot. Entries count from one; generations from zero — the asymmetry is the bootstrap fact made visible in the numbering.
