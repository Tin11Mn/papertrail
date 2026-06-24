# PaperTrail

> **논문에서 재현 가능한 결과까지, 모든 단계에 증거를 남깁니다.**

**언어:** [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Español](README.es.md) | [한국어](README.ko.md)

![demo](assets/demo.svg)

PaperTrail은 **Codex, Cursor, GitHub Copilot, Windsurf, Cline, 터미널**용 Skill입니다. 논문과 연결된 GitHub 저장소를 받아 안전한 재현 계획, 실행 증거, 우선순위가 있는 개선 보고서를 만듭니다.

## 왜 필요한가요?

논문 재현은 숨겨진 CUDA 버전, 누락된 데이터 스크립트, 모호한 README, 고정되지 않은 의존성, 기록되지 않은 seed 때문에 자주 멈춥니다. PaperTrail은 이를 검토 가능한 환경 계획, 로그, 산출물, 논문과의 명시적 차이로 바꿉니다.

## 핵심 기능

- 🔎 자연어, GitHub URL, arXiv 힌트에서 재현 작업을 파악합니다.
- 🧪 기본값은 검사와 계획이며, 외부 코드는 `--run`으로 명시 승인합니다.
- 🐳 의존성과 컨테이너 설정을 감지하고 필요하면 Dockerfile을 생성합니다.
- 🧾 명령 결과와 로그를 JSON 보고서로 보존합니다.
- 💡 의존성, 신뢰성, 성능, 코드 품질, 논문 정합성 개선안을 우선순위로 제시합니다.
- ✨ 자동화용 JSON과 협업용 Markdown을 함께 만들고 예상 산출물 존재 여부를 검증합니다.

## 5분 시작

```bash
git clone https://github.com/Tin11Mn/papertrail.git
cd papertrail
python -m venv .venv
pip install -e ".[dev]"
cp repro.yaml my-repro.yaml
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml
```

첫 실행은 clone과 검사만 수행합니다. `reports/repro-report.json`을 검토하고 최소 smoke command를 설정한 뒤, 승인되었을 때만 `--run`을 추가하세요.

## 연구자 중심 워크플로

1. `repro.yaml`의 `paper`에 데이터셋 revision, seed, 목표 metric, 평가 protocol을 기록합니다.
2. `--run` 없이 계획을 실행합니다. `train.py`, `main.py`, `run.py` 또는 tests를 찾으면 보고서에 `suggested_smoke_commands`가 표시됩니다.
3. 작고 검토한 명령만 `run`에 넣습니다. 논문의 전체 학습 명령이 수정 없이 동작한다고 가정하지 않습니다.
4. 검토 후에만 `--run`을 추가합니다. `runtime: docker`는 컨테이너에서 실행하며, `runtime: local`은 host에서 `install` 후 `run`을 실행합니다.
5. 산출물과 기록한 protocol을 논문과 비교합니다. checkpoint는 실행 증거일 뿐, 논문 재현의 증명은 아닙니다.

JSON과 협업자에게 공유하기 좋은 Markdown 보고서를 함께 만들려면 다음을 실행합니다.

```bash
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml --run --report-format both
```

보고서는 `expected_artifacts`에 지정한 checkpoint, 가중치 및 기타 산출물이 존재하는지 표시합니다. OpenAI 호환 제안 생성을 사용하려면 `PAPERTRAIL_LLM_URL`, `PAPERTRAIL_LLM_API_KEY`, 선택적으로 `PAPERTRAIL_LLM_MODEL`을 설정한 후 `--use-llm`을 추가하세요. 명시적 설정이 없으면 PaperTrail은 오프라인에서 결정적 규칙을 사용합니다.

## 생성된 파일의 의미

| 파일 | 용도 |
| --- | --- |
| `*.yaml`(예: `repro.yaml`) | 검토한 실험 계획입니다. workspace, runtime, 명령, 예상 산출물, 논문 protocol을 기록합니다. |
| `repro-report.md` | 연구자, 협업자, 지도교수가 읽는 사람이 이해하기 쉬운 증거 요약입니다. |
| `repro-report.json` | CI, Codex 또는 선택적 LLM 분석 단계가 사용하는 구조화된 증거입니다. |

YAML은 버전 관리하고, Markdown으로 실패를 논의하며, 다른 도구가 결과를 읽을 때는 JSON을 사용하세요.

## IDE 통합

### Codex

`skill/`을 `$CODEX_HOME/skills/papertrail`(일반적으로 `~/.codex/skills/papertrail`)에 복사한 뒤 새 Codex 대화에서 다음과 같이 요청합니다.

```text
Use PaperTrail to reproduce https://github.com/owner/repo
```

이 저장소 루트에서 CLI를 한 번 설치합니다.

```bash
pip install -e ".[dev]"
```

Codex는 먼저 `repro.yaml`을 만들거나 검토하고 계획만 실행해야 합니다. 명령을 확인한 뒤에만 `--run`을 승인하고, 실행 후 `reports/repro-report.md`와 `reports/repro-report.json`을 확인하세요.

- **Cursor:** `.cursor/commands/reproduce.md`를 복사하고 `/reproduce <GitHub URL>`을 사용합니다.
- **GitHub Copilot:** `.github/copilot-instructions.md`를 프로젝트에 추가합니다.
- **Windsurf / Cline:** `skill/SKILL.md`를 Skill 디렉터리에 설치합니다.

프레임워크 템플릿과 증거 기반 개선 규칙 기여를 환영합니다. GitHub Actions는 Python 3.10, 3.11, 3.12에서 테스트와 lint를 실행합니다. 도움이 되었다면 **Star**를 눌러 주세요.
