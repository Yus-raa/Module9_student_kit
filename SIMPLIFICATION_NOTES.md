# Module 9 — Simplified teaching edition

## Scope
- All eight notebooks remain in their original two-day order. Difficult expressions are broken into readable steps; repetitive work is reused or reduced. Static versioning table is now Markdown; no pandas code is needed for that table.
- The `aisvc` solution and starter files have been reviewed; dense expressions, metrics calculations, return dictionaries and cost calculations are clearer. Public functions, response fields, data, thresholds, and project files are retained. Student TODOs in drift, evaluation and telemetry remain incomplete.
- `mlops_lab.py` retains the same helper interface with clearer initialization and subprocess environment setup.
- Notebook outputs are cleared so students run cells in order. The original assessment, knowledge base, golden test cases, tests, CI workflow, requirements and Dockerfile are unchanged.

## Small corrections
- Notebook 01 now resets the RNG with `random.seed(None)` for the unfixed-seed demonstration and restores environment variables after the environment simulation. Folder fingerprints use portable relative names. Only the first matching expected value is edited in the demonstration copy.
- Notebook 05 uses ten requests rather than thirty for its latency exercise and reuses the prior snapshot so the metrics endpoint does not inflate the cost-per-request denominator.
- Notebook 06 handles a rule that never fires; the error rate retains two decimal places before alert comparison.
- The solution's telemetry percentile uses `math.ceil`, matching the documented nearest-rank calculation even for fractional ranks. Existing integer percentile tests still pass.
- Notebook 08 checks readiness and shuts down the local smoke-test server after use.

## Verification
- Python 3.13.5, original solution pytest suite: 17 passed.
- All eight notebooks: notebook-format and Python-syntax validated.
- Notebooks 01, 03–08: executed code cells in order, including local API smoke test, v1 passing and v2 failing the quality gate, local CI simulation and rollback. Plots were executed with a non-interactive backend.
- Notebook 02: MLflow was not installed in the verification environment, so its runtime is unverified. Install `requirements_module9.txt` and run it before class.
- The starter is deliberately unfinished; it is not expected to pass tests until students complete the TODOs. Docker builds, GitHub Actions, Python 3.15 and actual Jupyter UI rendering were not tested.

The priority is beginner readability, not minimum physical line count: explicit steps may occupy more lines than dense one-liners.
