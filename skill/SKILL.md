---
name: papertrail
description: Reproduce paper-backed GitHub repositories and generate evidence-based improvement reports. Use when a user asks to reproduce, run, validate, benchmark, or diagnose an open-source research or AI project, especially one linked to a paper, arXiv URL, model result, or experiment claim.
---

# PaperTrail

1. Extract the GitHub URL, paper URL, target metric, hardware constraints, and desired fidelity.
2. Fill the `paper` section of `repro.yaml` with dataset revision, seed, target metric, and evaluation protocol. Inspect the repository and prefer a small smoke run before full training.
3. Run `repro_vibe "reproduce <URL>" --config repro.yaml` first. It must not execute target commands yet. Read `suggested_smoke_commands` from the report and ask the user to review a selected command before adding it to `run`.
4. Explain whether `runtime: docker` or `runtime: local` is appropriate. Obtain explicit approval before passing `--run`.
5. Explain the generated files: `*.yaml` is the reviewed experiment plan; `repro-report.md` is the human-readable evidence summary; `repro-report.json` is the structured artifact for automation and later LLM analysis. Read both reports and separate observed facts from hypotheses.
6. Return ranked recommendations under blockers, reliability, performance, code quality, and paper alignment. Tailor environment advice to the selected runtime. State that artifacts demonstrate execution, not paper-level equivalence.

Never claim a paper is reproduced unless the target metric, seed, dataset version, and evaluation protocol are recorded.
