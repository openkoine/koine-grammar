---
koine: koine-grammar
status: settled
---

# koine-grammar — orient

koine-grammar is the self-hosting definition of the koine process (I-1): the grammar of the language every koine is written in. Its lexicon is that grammar — the rules that govern it are its own entries — and nothing here restates them. This file is paratext (D-9).

- Enter by traversing from the entry your matter touches — not from I-1 unless the matter is purpose; the root is ignorant of its consequences by design (R-24): `python3 tools/koine_traverse.py <id> <degree>` (R-7, P-1).
- `schema.yaml` is the authority for enums, key sets, and surfaces. `graph.json` and `lexicon.md` are derived, and so is the `extensions` block of `koine.yaml`; never hand-edit them (R-19).
- Tools need Python 3 and PyYAML (`pip install pyyaml`); tests: `python3 -m unittest discover -s tests`. Commands are written `python3`; where the interpreter is named `python`, as on Windows, use that.
- Author or amend an entry as a file, then `python3 tools/koine_lint.py && python3 tools/koine_build.py --check` before committing.
- Before any boundary that loses context, run `python3 tools/koine_gate.py` (R-2).
- Surfaces: `lexicon/` · `working.md` · `suspense.md` · `rationale/` · `generations/` (D-8).
- The seal manifest is `generations/gen-0.md`; the task ledger is `generations/tasks.md`.
