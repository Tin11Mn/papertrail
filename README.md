# PaperTrail

> **Follow the evidence from paper to reproducible result.**

**Languages:** [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Español](README.es.md) | [한국어](README.ko.md)

[![GitHub stars](https://img.shields.io/github/stars/Tin11Mn/papertrail?style=for-the-badge)](https://github.com/Tin11Mn/papertrail/stargazers)
[![License](https://img.shields.io/github/license/Tin11Mn/papertrail?style=for-the-badge)](LICENSE)
[![Version](https://img.shields.io/pypi/v/papertrail?style=for-the-badge)](https://pypi.org/project/papertrail/)
[![Docker pulls](https://img.shields.io/docker/pulls/tin11mn/papertrail?style=for-the-badge)](https://hub.docker.com/r/tin11mn/papertrail)

![demo](assets/demo.svg)

PaperTrail is a Skill for **Codex, Cursor, GitHub Copilot, Windsurf, Cline, and the terminal**. Give it a paper repository; it creates a safe reproduction plan, preserves evidence, and writes a ranked improvement report.

## Why this Skill?

Reproducing a paper should not mean archaeology: CUDA versions hidden in issues, missing dataset scripts, vague READMEs, unpinned dependencies, and results that silently rely on another seed. PaperTrail turns this fog into an environment plan, logs, artifacts, and clear gaps between repository and paper.

## Features

- 🔎 **Intent to plan** — parse natural language, GitHub URLs, and arXiv hints.
- 🧪 **Safe-by-default execution** — inspect first; external commands require `--run`.
- 🐳 **Environment archaeology** — detect manifests and generate a focused Dockerfile.
- 🧾 **Evidence report** — preserve command output in machine-readable JSON.
- 💡 **Actionable improvements** — rank dependency, reliability, performance, quality, and paper-alignment fixes.
- ✨ **Shareable reports** — publish JSON for automation and Markdown for collaborators, with artifact pass/fail evidence.

## Quick start — under 5 minutes

```bash
git clone https://github.com/Tin11Mn/papertrail.git
cd papertrail
python -m venv .venv
# macOS/Linux: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
pip install -e ".[dev]"
cp repro.yaml my-repro.yaml
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml
```

The first run clones and inspects only. Review `reports/repro-report.json`, set the smallest safe commands in `my-repro.yaml`, then explicitly authorize execution:

```bash
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml --run
```

Write a teammate-friendly report as well as JSON:

```bash
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml --run --report-format both
```

To opt into an OpenAI-compatible reviewer, set `PAPERTRAIL_LLM_URL`, `PAPERTRAIL_LLM_API_KEY`, and optionally `PAPERTRAIL_LLM_MODEL`, then add `--use-llm`. PaperTrail sends only the structured repository/run evidence it has collected; without those variables it stays offline and uses deterministic advice.

```bash
docker build -t papertrail . && docker run --rm -v "${PWD}:/work" -w /work papertrail "reproduce https://github.com/pytorch/vision"
```

## Example: reproduce ResNet

Ask your vibe coding assistant: **“Use PaperTrail to reproduce ResNet from https://github.com/KaimingHe/deep-residual-networks and compare the reported ImageNet top-1 result.”**

```yaml
project_name: resnet-smoke
runtime: docker
install:
  - pip install -r requirements.txt
run:
  - python train.py --epochs 1 --batch-size 2
expected_artifacts: [checkpoints/]
```

Start with a one-epoch smoke run; only then scale to the exact paper protocol. Record dataset split, augmentation, optimizer schedule, seed, hardware, and target metric before claiming a reproduction.

## Researcher-first workflow

1. Fill in the `paper` section of `repro.yaml`: dataset revision, seed, target metric, and evaluation protocol.
2. Run planning mode with no `--run`. The report lists `suggested_smoke_commands` when PaperTrail finds `train.py`, `main.py`, `run.py`, or tests.
3. Copy a small, reviewed command into `run`; do not assume a full training command from the paper will work unchanged.
4. Pass `--run` only after review. With `runtime: docker`, PaperTrail builds `Dockerfile.papertrail` and runs every configured command inside the container. With `runtime: local`, it runs `install` before `run` on your host.
5. Compare reported artifacts and recorded protocol against the paper. A checkpoint proves a run happened, not that the paper was reproduced.

## Improvement reports

PaperTrail emits `reports/repro-report.json` with blockers, reliability, performance, code quality, and paper alignment. Typical recommendations include pinning versions when a manifest is missing, adding a Dockerfile, adding a one-batch smoke test, profiling slow data loading, and recording the paper's exact evaluation protocol.

```json
{"blockers":[{"issue":"No dependency manifest","action":"Pin Python and package versions."}],"reliability":[{"issue":"No container","action":"Commit generated Dockerfile.papertrail."}],"performance":[],"code_quality":[{"issue":"No test suite","action":"Add a smoke test for one training batch."}],"paper_alignment":[{"issue":"Metrics need verification","action":"Record seed, dataset revision, hardware, and paper target metric."}]}
```

## What do the generated files mean?

| File | Purpose |
| --- | --- |
| `*.yaml` (for example `repro.yaml`) | The reviewed experiment plan: workspace, runtime, commands, expected artifacts, and paper protocol. |
| `repro-report.md` | A human-readable evidence summary for you, collaborators, and an advisor. |
| `repro-report.json` | The same evidence in a structured form for CI, Codex, or an optional LLM analysis step. |

Keep YAML under version control; use Markdown to discuss failures; use JSON when another tool must consume the results.

## Vibe coding integrations

### Codex

Install the portable Skill by copying `skill/` to `$CODEX_HOME/skills/papertrail` (usually `~/.codex/skills/papertrail`), then start a new Codex conversation and ask:

```text
Use PaperTrail to reproduce https://github.com/owner/repo
```

Install the companion CLI from this repository once:

```bash
pip install -e ".[dev]"
```

Codex should first create or review `repro.yaml` and run a planning-only command. Approve `--run` only after reviewing the commands; read `reports/repro-report.md` and `reports/repro-report.json` after execution.

### Cursor

Copy `.cursor/commands/reproduce.md` into your project and use `/reproduce <GitHub URL>`. It plans first and asks before it runs external repository commands.

### GitHub Copilot

Copy `.github/copilot-instructions.md` into your project. Ask Copilot Chat: “Reproduce this repository with PaperTrail: `<url>`.” It follows inspect → approve → run.

### Windsurf / Cline

Copy `skill/SKILL.md` into the configured skills directory, or paste its workflow into project rules. Then ask: “Use PaperTrail to reproduce `<url>` and give a ranked improvement report.”

## Architecture

```text
src/papertrail/       CLI, intent parsing, cloning, environment plans, execution, reports
skill/                Portable SKILL.md and agent metadata
.cursor/commands/     Cursor-native slash command
.github/              Copilot project instructions
tests/                Unit tests for parsing and advice rules
assets/               Logo and demo placeholder
```

## Contributing

Add a PyTorch, JAX, or LLM-serving `repro.yaml` template with a smoke command, expected artifact, constraints, and source link. Add advice rules only when there is an observable signal, with a test. See [CONTRIBUTING.md](CONTRIBUTING.md).

## FAQ

**Does PaperTrail execute unknown code automatically?** No; planning is default and `--run` is explicit.

**Does it prove the paper?** No; it captures evidence needed for a defensible comparison.

**Does it need an LLM API key?** No; deterministic offline rules work out of the box, and `build_prompt` supports an approved LLM integration.

## Star history

If PaperTrail saves you from one dependency rabbit hole, please click **Star**—it helps the next researcher find it.

[![Star History Chart](https://api.star-history.com/svg?repos=Tin11Mn/papertrail&type=Date)](https://star-history.com/#Tin11Mn/papertrail&Date)

## Acknowledgements

Built for everyone who has read “we release the code” and opened a 2019 `requirements.txt`. Thanks to open-source maintainers, reproducibility reviewers, and researchers who publish enough detail for the rest of us to stand on their shoulders.
