# Module 9 — MLOps and LLMOps | Two-day learning kit

The original five session packs are consolidated according to the supplied two-day `Module9_Agenda.pdf`. All eight notebooks and both projects are retained. This teaching revision simplifies code, expands difficult expressions into clear steps, removes nonessential demo code, and keeps the original learning objectives. The original D1–D5 labels inside notebooks and the project brief refer to their source sessions.

## Day 1 — Lifecycle and evaluation (original D1 + D2)
Open the notebooks in `Day_1_Lifecycle_and_Evaluation/` in this order:
1. `01_lifecycle_and_reproducibility.ipynb`
2. `02_experiment_tracking_with_mlflow.ipynb`
3. `03_evaluation_dataset_and_metrics.ipynb`
4. `04_quality_gate_and_regression.ipynb`

## Day 2 — Operate, release, deliver (original D3 + D4 + D5)
Open the notebooks in `Day_2_Operate_Release_and_Deliver/` in this order:
5. `05_telemetry_and_logging.ipynb`
6. `06_drift_alerts_and_incident_diagnosis.ipynb`
7. `07_ci_pipeline_and_quality_gates.ipynb`
8. `08_containers_release_and_rollback.ipynb`

Then open `Day_2_Operate_Release_and_Deliver/Project/Module9_D5_Project_Brief.pdf` and `STARTER_README.md`. Complete `project/starter/`; `project/solution/` is the reference implementation also used by the eight notebooks. The project brief retains its original instructions and assessment criteria.

## Setup (once for both days)
Extract the entire archive together. Open a terminal in `module9/`:
```text
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements_module9.txt
```
On macOS/Linux, activate using `source .venv/bin/activate` instead.
Open each notebook with the virtual environment kernel and run cells from top to bottom. Keep `mlops_lab.py`, `project/`, and the two day folders together. Notebook setup locates the shared module root by walking up the directory tree.

## Shared resources
- `mlops_lab.py`: notebook helpers.
- `project/solution/`: reference service, tests, golden dataset, sample logs, Dockerfile and CI workflow.
- `project/starter/`: student project template.
- `requirements_module9.txt`: module dependencies.
- `Module9_Agenda.pdf`: original two-day agenda.
- `README_original.md`: original kit instructions and preparation limitations.

The original kit states that labs run offline after dependencies are installed (mock model, SQLite for MLflow). Docker is optional. It recommends Python 3.15 but was prepared on Python 3.13; real GitHub Actions and Docker builds were not tested in the original preparation environment. This teaching revision was tested on Python 3.13.5: all 17 original solution tests passed and notebooks 01, 03–08 executed cell-by-cell locally. Notebook 02 was syntax/format checked but not executed because MLflow was unavailable. Real Docker builds, GitHub Actions and Python 3.15 were not tested.
