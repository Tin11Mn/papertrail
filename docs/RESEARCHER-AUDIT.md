# Researcher workflow audit

## Walkthrough

Persona: a graduate student finds a promising paper and its GitHub repository, has limited GPU time, and needs a defensible smoke reproduction before changing code.

| Step | Friction found | Impact | v0.3 change |
| --- | --- | --- | --- |
| Install the Skill | The workflow did not say which outputs establish success. | The student could mistake a successful process exit for a reproduction. | `paper` metadata records dataset, seed, target metric, and protocol. |
| Create `repro.yaml` | A hard-coded `python train.py` is wrong for many repositories. | First run fails before useful evidence exists. | Planning discovers likely smoke commands but never executes them automatically. |
| Prepare dependencies | `install` existed in config but was not executed. | A config looked complete while runs still failed on imports. | Local runtime executes install then run; Docker runtime bakes install into its image. |
| Use Docker | Docker mode generated a plan but ran commands on the host. | Environment claims were misleading and host pollution remained possible. | Docker mode builds and runs commands inside the generated image. |
| Diagnose failure | A timeout could abort the CLI before any report was saved. | Expensive failed runs lost their strongest evidence. | Failures and timeouts become report entries. |
| Compare to paper | Artifact existence alone did not capture protocol. | “Reproduced” could be claimed without metric alignment. | The report includes paper metadata and marks metric verification as still required. |

## Remaining limitations

PaperTrail cannot automatically obtain gated datasets, infer every training command, reserve GPUs, or prove numerical equivalence. It makes those gaps explicit instead of hiding them.
