# Model card: Observable AI Service (mock model)

| Item | Value |
|---|---|
| Purpose | Answer employee policy questions from six short documents |
| Model / prompt | `mock-2025-01` / `v1` (grounded) |
| Not for | Legal, medical or personal-data questions; the service refuses what the documents do not cover |
| Evaluation set | `eval/golden_cases.jsonl`, 20 fixed cases (16 answerable, 4 out of scope) |
| Release gate | correctness 0.85, groundedness 0.90, refusal accuracy 1.0, retrieval hit rate 0.90, latency p95 200 ms |
| Known limits | Keyword retrieval; answers use one passage; invented detail is caught only by the groundedness metric |
| Privacy | Questions are logged as a short hash, never as text |
| Owner / contact | Fill in your team name here |
