# Observable AI Service (Module 9 project, solution)

A small AI service with everything an operator needs: **versions in every log line, an evaluation gate that can fail, CI, a container and a release checklist.** The model is a mock, so everything runs offline.

## Run it
```text
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m pytest                                        # 17 tests
python evaluate.py                                      # the quality gate (exit code 0 = pass)
python evaluate.py --prompt-version v2                  # a worse prompt: the gate FAILS (exit code 1)
uvicorn aisvc.main:app --port 8000                      # run the service; JSON logs print to the console
python smoke_test.py http://127.0.0.1:8000              # check the running service
```

## Map
| Part | File |
|---|---|
| App, routes, error envelope | `aisvc/main.py` |
| Logs, request id, metrics (latency p50/p95, error rate, tokens, cost) | `aisvc/telemetry.py` |
| Retrieval and the (mock) model | `aisvc/retrieval.py`, `aisvc/provider.py`, `aisvc/service.py` |
| Evaluation pipeline and release gate | `aisvc/evaluation.py`, `evaluate.py`, `eval/golden_cases.jsonl`, `eval/thresholds.json` |
| Drift check (PSI) | `aisvc/drift.py` |
| CI | `.github/workflows/ci.yml` |
| Container and smoke test | `Dockerfile`, `smoke_test.py` |
| Release process | `RELEASE.md`, `CHANGELOG.md`, `MODEL_CARD.md` |
| Prepared failure for practice | `logs/sample_failure.jsonl` (made by `make_sample_logs.py`) |

## Things to try (failure injection)
```text
SERVICE_SIMULATE_FAILURE=timeout uvicorn aisvc.main:app    # every request returns a clean 504 and an ERROR log line
SERVICE_PROVIDER_DELAY_MS=300 uvicorn aisvc.main:app       # slow model: watch latency_ms and /v1/metrics
```

## Not tested here
The GitHub Actions workflow and the Docker image are written but were not run in the preparation environment (no GitHub runner, no Docker daemon). Run them once before the class.
