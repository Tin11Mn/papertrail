# PaperTrail

> **論文から再現可能な結果まで、証拠を残す。**

**Languages:** [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Español](README.es.md) | [한국어](README.ko.md)

![demo](assets/demo.svg)

PaperTrail は、**Codex、Cursor、GitHub Copilot、Windsurf、Cline、ターミナル**向けの Skill です。論文に紐づく GitHub リポジトリから、安全な再現計画、実行証拠、優先順位付きの改善レポートを作成します。

## なぜ必要？

論文再現では、隠れた CUDA バージョン、不足したデータセットスクリプト、曖昧な README、固定されていない依存関係、未記録の seed が障害になります。PaperTrail はそれらを、レビュー可能な環境計画、ログ、成果物、論文との差分に変換します。

## 主な機能

- 🔎 自然言語、GitHub URL、arXiv ヒントから再現タスクを解析。
- 🧪 既定では検査と計画のみ。外部コードは `--run` で明示承認。
- 🐳 依存関係とコンテナ設定を検出し、必要時に Dockerfile を生成。
- 🧾 コマンド結果とログを JSON レポートに保存。
- 💡 依存関係、信頼性、性能、品質、論文整合性の改善案を提示。
- ✨ 自動化用 JSON と共有用 Markdown を出力し、期待する成果物の有無も検証。

## 5 分で開始

```bash
git clone https://github.com/Tin11Mn/papertrail.git
cd papertrail
python -m venv .venv
pip install -e ".[dev]"
cp repro.yaml my-repro.yaml
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml
```

最初の実行は clone と検査のみです。`reports/repro-report.json` を確認し、smoke command を設定してから `--run` を追加してください。

## 研究者向けワークフロー

1. `repro.yaml` の `paper` にデータセット revision、seed、目標 metric、評価 protocol を記録します。
2. `--run` なしで計画します。`train.py`、`main.py`、`run.py`、または tests があれば、レポートに `suggested_smoke_commands` が表示されます。
3. 小さくレビュー済みのコマンドだけを `run` に入れます。論文の完全学習コマンドをそのまま仮定しません。
4. 確認後にのみ `--run` を渡します。`runtime: docker` はコンテナ内で実行し、`runtime: local` は host 上で `install` の後に `run` を実行します。
5. 生成物と記録した protocol を論文と比較します。checkpoint は実行の証拠であり、論文再現の証明ではありません。

JSON と共同研究者向け Markdown の両方を出力するには、次を実行します。

```bash
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml --run --report-format both
```

レポートは `expected_artifacts` の checkpoint、重み、その他の成果物が存在するかを示します。OpenAI 互換の提案生成を有効化するには `PAPERTRAIL_LLM_URL`、`PAPERTRAIL_LLM_API_KEY`、任意の `PAPERTRAIL_LLM_MODEL` を設定し、`--use-llm` を追加してください。明示設定がなければ、PaperTrail はオフラインの決定的ルールを使用します。

## 生成されるファイル

| ファイル | 用途 |
| --- | --- |
| `*.yaml`（例: `repro.yaml`） | レビュー済み実験計画。workspace、runtime、コマンド、期待成果物、論文 protocol を保存。 |
| `repro-report.md` | 研究者、共同研究者、指導教員が読むための証拠サマリー。 |
| `repro-report.json` | CI、Codex、または任意の LLM 分析向けの構造化証拠。 |

YAML はバージョン管理し、Markdown で失敗を議論し、他ツールが結果を読むときは JSON を使います。

## IDE 統合

### Codex

`skill/` を `$CODEX_HOME/skills/papertrail`（通常は `~/.codex/skills/papertrail`）へコピーし、新しい Codex 会話で次のように依頼します。

```text
Use PaperTrail to reproduce https://github.com/owner/repo
```

このリポジトリのルートで一度 CLI をインストールします。

```bash
pip install -e ".[dev]"
```

Codex は最初に `repro.yaml` を作成または確認し、計画のみを実行します。コマンドを確認してから `--run` を承認し、実行後は `reports/repro-report.md` と `reports/repro-report.json` を確認してください。

- **Cursor：** `.cursor/commands/reproduce.md` をコピーして `/reproduce <GitHub URL>` を使用。
- **GitHub Copilot：** `.github/copilot-instructions.md` をプロジェクトに追加。
- **Windsurf / Cline：** `skill/SKILL.md` を Skill ディレクトリに追加。

改善ルールやフレームワーク用テンプレートへの貢献を歓迎します。GitHub Actions は Python 3.10、3.11、3.12 でテストと lint を実行します。役に立ったら **Star** をお願いします。
