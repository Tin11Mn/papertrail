---
description: Reproduce a paper-backed GitHub repository with PaperTrail
---

Ask for the repository URL and optional paper URL if they are missing. Then create or update
`repro.yaml` with the smallest safe smoke command. Run `repro_vibe "reproduce $ARGUMENTS" --config repro.yaml`
to inspect and generate a plan. Explain the plan and ask the user before any `--run` execution.
After approval, read `reports/repro-report.json` and summarize blockers plus ranked improvements.
Never invent benchmark results; preserve failing logs and trace recommendations to evidence.
