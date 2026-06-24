# PaperTrail

> **De un paper a un resultado reproducible, con evidencia en cada paso.**

**Idiomas:** [English](README.md) | [简体中文](README.zh-CN.md) | [日本語](README.ja.md) | [Español](README.es.md) | [한국어](README.ko.md)

![demo](assets/demo.svg)

PaperTrail es una Skill para **Codex, Cursor, GitHub Copilot, Windsurf, Cline y la terminal**. Recibe un repositorio asociado a un paper, crea un plan seguro de reproducción, conserva evidencia y entrega un informe de mejoras priorizado.

## ¿Por qué?

Reproducir un paper suele bloquearse por versiones de CUDA ocultas, scripts de datos ausentes, README ambiguos, dependencias sin fijar y seeds no documentadas. PaperTrail convierte esa niebla en un plan de entorno, logs, artefactos y diferencias explícitas respecto al paper.

## Características

- 🔎 Interpreta lenguaje natural, URL de GitHub y referencias de arXiv.
- 🧪 Inspecciona y planifica por defecto; `--run` autoriza código externo explícitamente.
- 🐳 Detecta dependencias y genera un Dockerfile cuando hace falta.
- 🧾 Guarda resultados y logs en un informe JSON.
- 💡 Prioriza mejoras de dependencias, fiabilidad, rendimiento, calidad y alineación con el paper.
- ✨ Genera JSON para automatización y Markdown para colaboración, y valida los artefactos esperados.

## Inicio en 5 minutos

```bash
git clone https://github.com/Tin11Mn/papertrail.git
cd papertrail
python -m venv .venv
pip install -e ".[dev]"
cp repro.yaml my-repro.yaml
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml
```

La primera ejecución solo clona e inspecciona. Revisa `reports/repro-report.json`, define el smoke command mínimo y añade `--run` únicamente cuando lo apruebes.

## Flujo para investigadores

1. Completa `paper` en `repro.yaml`: revisión del dataset, seed, métrica objetivo y protocolo de evaluación.
2. Ejecuta la planificación sin `--run`. El informe mostrará `suggested_smoke_commands` cuando encuentre `train.py`, `main.py`, `run.py` o pruebas.
3. Copia a `run` solamente un comando pequeño y revisado; no supongas que el entrenamiento completo del paper funcionará sin cambios.
4. Añade `--run` solo tras revisarlo. `runtime: docker` ejecuta dentro del contenedor; `runtime: local` ejecuta `install` antes de `run` en el host.
5. Compara los artefactos y el protocolo registrado con el paper. Un checkpoint prueba una ejecución, no una reproducción del paper.

Para producir JSON y un informe Markdown fácil de compartir:

```bash
repro_vibe "reproduce https://github.com/pytorch/vision" --config my-repro.yaml --run --report-format both
```

El informe muestra si existen checkpoints, pesos u otros elementos de `expected_artifacts`. Para activar el generador de sugerencias compatible con OpenAI, configura `PAPERTRAIL_LLM_URL`, `PAPERTRAIL_LLM_API_KEY` y, opcionalmente, `PAPERTRAIL_LLM_MODEL`; después añade `--use-llm`. Sin esa configuración explícita, PaperTrail permanece sin conexión y usa reglas deterministas.

## ¿Qué significan los archivos generados?

| Archivo | Propósito |
| --- | --- |
| `*.yaml` (por ejemplo, `repro.yaml`) | Plan de experimento revisado: workspace, runtime, comandos, artefactos esperados y protocolo del paper. |
| `repro-report.md` | Resumen de evidencia legible para investigadores, colaboradores y supervisores. |
| `repro-report.json` | Evidencia estructurada para CI, Codex o un paso opcional de análisis con LLM. |

Guarda el YAML en control de versiones; usa Markdown para discutir fallos y JSON cuando otra herramienta deba leer los resultados.

## Integración con IDE

### Codex

Copia `skill/` en `$CODEX_HOME/skills/papertrail` (normalmente `~/.codex/skills/papertrail`), abre una conversación nueva de Codex y pide:

```text
Use PaperTrail to reproduce https://github.com/owner/repo
```

Instala una vez la CLI desde la raíz de este repositorio:

```bash
pip install -e ".[dev]"
```

Codex debe crear o revisar primero `repro.yaml` y ejecutar solo la planificación. Aprueba `--run` después de revisar los comandos; al terminar, consulta `reports/repro-report.md` y `reports/repro-report.json`.

- **Cursor:** copia `.cursor/commands/reproduce.md` y usa `/reproduce <GitHub URL>`.
- **GitHub Copilot:** copia `.github/copilot-instructions.md` al proyecto.
- **Windsurf / Cline:** instala `skill/SKILL.md` en el directorio de Skills.

Aceptamos contribuciones de plantillas y reglas de recomendación basadas en evidencia. GitHub Actions ejecuta pruebas y lint en Python 3.10, 3.11 y 3.12. Si te evita una tarde de depuración, deja una **Star**.
