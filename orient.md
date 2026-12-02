---
koine: koine-grammar
status: settled
---

# koine-grammar — orient

koine-grammar is the self-hosting definition of the koine process (I-1): the grammar of the language every koine is written in. Its lexicon is that grammar — the rules that govern it are its own entries — and nothing here restates them. This file is paratext (D-9).

- Enter by traversing from the entry your matter touches — not from I-1 unless the matter is purpose; the root is ignorant of its consequences by design (R-24): `koine-traverse <id> <degree>` (R-7, P-1).
- `schema.yaml` is the authority for enums, key sets, and surfaces. `graph.json` and `lexicon.md` are derived, and so is the `extensions` block of `koine.yaml`; never hand-edit them (R-19).
- The checker is `koine-check`, a package of koine-tools installed on its own; this koine carries no copy of it. Its commands read the koine in the current directory, or the one `--root` names. It needs Python 3.11+ and PyYAML.
- Author or amend an entry as a file, then `koine-lint && koine-build --check` before committing.
- Before any boundary that loses context, run `koine-gate` (R-2).
- Surfaces: `lexicon/` · `working.md` · `suspense.md` · `rationale/` · `generations/` (D-8).
- The seal manifest is `generations/gen-0.md`; the task ledger is `generations/tasks.md`.
