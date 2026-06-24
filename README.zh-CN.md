# PaperTrail

> **从论文到可复现结果，让每一步都有证据。**

**语言：** [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Español](README.es.md) | [한국어](README.ko.md)

![demo](assets/demo.svg)

PaperTrail 是面向 **Codex、Cursor、GitHub Copilot、Windsurf、Cline 和终端** 的 Skill。输入论文相关 GitHub 仓库，它会生成安全的复现计划、保存过程证据，并给出按优先级排序的改进报告。

## 为什么需要它？

复现论文常常卡在隐藏的 CUDA 版本、缺失的数据脚本、模糊的 README、未锁定的依赖，以及未记录的随机种子。PaperTrail 将这些问题变成可审阅的环境计划、日志、产物和论文对齐差异。

## 核心特性

- 🔎 从自然语言、GitHub URL 和 arXiv 链接解析复现任务。
- 🧪 默认只检查和规划；运行第三方代码必须显式传入 `--run`。
- 🐳 识别依赖与容器配置，并在需要时生成 Dockerfile。
- 🧾 生成机器可读的日志、命令结果与复现报告。
- 💡 给出依赖、可靠性、性能、代码质量和论文对齐建议。
- ✨ 同时生成便于自动化的 JSON 和便于协作的 Markdown 报告，并验证预期产物是否存在。

## 五分钟开始

```bash
git clone https://github.com/Tin11Mn/papertrail.git
cd papertrail
python -m venv .venv
pip install -e ".[dev]"
cp repro.yaml my-repro.yaml
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml
```

首次命令只克隆与检查，不会运行目标项目。审阅 `reports/repro-report.json` 并修改最小 smoke command 后，再执行：

## 研究生复现流程

1. 填写 `repro.yaml` 的 `paper`：数据集版本、seed、目标指标与评估协议。
2. 不加 `--run` 执行规划。若仓库存在 `train.py`、`main.py`、`run.py` 或测试，报告会给出 `suggested_smoke_commands`。
3. 复制并审阅一个小型命令到 `run`；不要假设论文中的完整训练命令能直接工作。
4. 确认后才传入 `--run`。`runtime: docker` 会构建 `Dockerfile.papertrail` 并在容器内执行；`runtime: local` 会先在本机执行 `install`，再执行 `run`。
5. 将产物和记录的协议与论文对比。生成 checkpoint 只能证明跑过，不代表已经复现论文。

```bash
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml --run
```

同时生成 JSON 与适合发给合作者的 Markdown 报告：

```bash
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml --run --report-format both
```

报告会显示 `expected_artifacts` 中的 checkpoint、权重或其他目标产物是否存在。若要启用兼容 OpenAI 的建议生成器，请设置 `PAPERTRAIL_LLM_URL`、`PAPERTRAIL_LLM_API_KEY` 和可选的 `PAPERTRAIL_LLM_MODEL`，再增加 `--use-llm`。未显式配置时，PaperTrail 保持离线并使用确定性规则。

## 生成的文件有什么用？

| 文件 | 用途 |
| --- | --- |
| `*.yaml`（如 `repro.yaml`） | 经过审阅的实验计划：仓库目录、运行环境、命令、预期产物与论文协议。 |
| `repro-report.md` | 面向研究者、合作者和导师的可读证据摘要。 |
| `repro-report.json` | 面向 CI、Codex 或可选 LLM 分析的结构化证据。 |

建议将 YAML 纳入版本控制；用 Markdown 讨论失败；当其他工具需要消费结果时使用 JSON。

## ResNet 示例

对 IDE 助手说：`Use PaperTrail to reproduce ResNet from https://github.com/KaimingHe/deep-residual-networks and compare the ImageNet top-1 result.`

先使用单 epoch、小 batch 的 smoke run；扩展到完整实验前，记录数据集划分、增强、优化器、随机种子、硬件和目标指标。

## IDE 集成

### Codex

将 `skill/` 复制到 `$CODEX_HOME/skills/papertrail`（通常是 `~/.codex/skills/papertrail`），再新开一个 Codex 对话并输入：

```text
用 PaperTrail 复现这个论文仓库：https://github.com/owner/repo
```

在本仓库根目录安装一次 CLI：

```bash
pip install -e ".[dev]"
```

Codex 应先创建或审阅 `repro.yaml`，并执行只规划的命令。确认命令安全后才授权 `--run`；执行结束后查看 `reports/repro-report.md` 与 `reports/repro-report.json`。

- **Cursor：** 复制 `.cursor/commands/reproduce.md` 后使用 `/reproduce <GitHub URL>`。
- **GitHub Copilot：** 复制 `.github/copilot-instructions.md`，在 Chat 中要求使用 PaperTrail。
- **Windsurf / Cline：** 将 `skill/SKILL.md` 安装进对应的 Skill 目录。

## 贡献与 Star

欢迎添加框架模板或基于可观察证据的建议规则；请同步添加测试。GitHub Actions 会在 Python 3.10、3.11、3.12 上运行测试与 lint。若它替你省下一次依赖排障，欢迎点亮 **Star**。
