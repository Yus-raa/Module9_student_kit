# Module 9: MLOps and LLMOps (kit)

Everything runs **offline** (mock model, SQLite for MLflow). A Python 3.15 virtual environment is recommended.

| Session | Folder | Notebooks |
|---|---|---|
| D1 | `D1_Lifecycle_and_Experiment_Tracking` | 01 lifecycle and reproducibility, 02 experiment tracking with MLflow |
| D2 | `D2_Evaluation_Pipelines` | 03 evaluation dataset and metrics, 04 quality gate and regression |
| D3 | `D3_Deployment_Monitoring_Drift_Observability` | 05 telemetry and logging, 06 drift, alerts and incident diagnosis |
| D4 | `D4_CICD_Containers_and_Release_Management` | 07 CI pipeline and quality gates, 08 containers, release and rollback |
| D5 | `D5_Project_Observable_Evaluated_AI_Service` | project brief; `project/starter` (students) and `project/solution` (trainer) |

Shared files: `mlops_lab.py` (helpers), `project/solution` (the service all notebooks use), `Module9_Agenda.pdf`.

## Setup
```text
python -m venv .venv
.venv\Scripts\activate            # macOS/Linux: source .venv/bin/activate
pip install -r requirements_module9.txt
```
Open a notebook in any `D*` folder and run it top to bottom. Extract all session zips into the **same** `module9` folder.

## Not tested in the preparation environment
GitHub Actions (`ci.yml`) and Docker builds. The notebooks replay the CI stages locally and review the Dockerfile; run the real thing once before class. Python 3.15 was not available; everything ran on Python 3.13.
