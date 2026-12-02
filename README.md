# koine-grammar

The corpus is `lexicon/`; this file is paratext (D-9) and not normative. Start with `orient.md`.

A koine is an engineered medium for shared understanding between humans and generative agents. Human mind-sharing runs on language: common vocabulary and structure let a reader reconstruct a writer's idea, and at maturity the book is enough — the reader remembers what they have read and can hold the whole work. A generative agent has neither property. Every session starts with no memory of any prior one, and within a session it holds only a bounded fraction of any substantial corpus. A book handed to that reader fails, not for lack of intelligence, but because the medium was engineered for a different reader.

The full account of the medium, its two constraints, and this corpus's generality frame is the root's deferred rationale, `rationale/I-1-purpose.md` (R-11); this file does not restate it.

## Working here

- Enter by traversing from the entry your matter touches: `koine-traverse <id> <degree>`.
- `schema.yaml` is the authority for enums, key sets, and surfaces. `graph.json` and `lexicon.md` are derived, and so is the `extensions` block of `koine.yaml`; never hand-edit them (R-19).
- The checker is [`koine-check`](https://github.com/OpenKoine/koine-check), installed on its own; this repository carries no copy of it. It needs Python 3.11+ and PyYAML: `pip install "koine-check @ git+https://github.com/OpenKoine/koine-check"`. Its commands read the koine in the current directory, or the one `--root` names.
- Validate before committing: `koine-lint && koine-build --check`.
- Prose is one line per paragraph; let your editor soft-wrap. A hard wrap splits phrases that a reader may search for and turns a one-word edit into a multi-line diff (R-19).
- Before any boundary that loses context, run `koine-gate`.

## Licensing

Four layers, one grant each. Everything is given away except the name.

- Prose — the corpus and its surfaces (`lexicon/`, `rationale/`, `working.md`, `suspense.md`, `generations/`, `orient.md`, `AGENTS.md`, this file) and the derived views `lexicon.md` and `graph.json`: Creative Commons Attribution 4.0 International, `LICENSE-CC-BY-4.0`.
- Schema — `schema.yaml`, `koine.yaml`, and the repository dotfiles: Apache License 2.0, `LICENSE`.
- Patents — the Open Web Foundation Final Specification Agreement 1.0, Patent Only, reproduced verbatim and executed by OpenKoine Foundation, Inc. for each sealed generation, with an addendum identifying the Specification and its required portions (D-16): `PATENTS`. A royalty-free, irrevocable non-assert reaching conformant implementations of a listed generation and nothing else.
- Marks — none. No license in this repository grants any trademark right; OpenKoine and the OpenKoine marks identify OpenKoine and are expressly excluded from every grant above.

Copyright 2026 OpenKoine Foundation, Inc. Author and approver of record for Generation 0: Brett E Wheeler (P-4, `generations/gen-0.md`). Licensing is repository-level paratext (D-9), like `koine.yaml`; no entry depends on it.
