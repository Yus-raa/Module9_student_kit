# Release and rollback checklist

## Before the release (all must be green)
- [ ] `python -m pytest` passes
- [ ] `python evaluate.py` prints `GATE: PASSED` and the report is saved (`reports/eval_report.json`)
- [ ] Model, prompt and config versions updated and written in `CHANGELOG.md`
- [ ] `MODEL_CARD.md` updated (what changed, known limits, evaluation numbers)
- [ ] Image builds and `python smoke_test.py` passes against staging
- [ ] No secrets in the code or the image; secrets come from the CI/CD settings

## Release
1. Merge to `main`, create a tag such as `v1.2.0` (the tag is the release version).
2. CI builds the image tagged with the version **and** the commit id.
3. Deploy to **staging**, run the smoke test, then promote to production.
4. Watch the dashboard for 30 minutes: error rate, latency p95, cost per request, refusal rate.

## Roll back when
- error rate above 5% for 5 minutes, or latency p95 above 2 seconds for 10 minutes, or the groundedness spot-check fails.

## Rollback steps
1. Redeploy the previous image tag (for example `v1.1.0`). Do not rebuild.
2. Run the smoke test again.
3. Write a short incident note: what happened, how it was detected, which alert should have fired earlier.
