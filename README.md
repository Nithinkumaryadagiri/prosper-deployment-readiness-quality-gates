# Deployment Readiness and Quality Gates

Runs synthetic pre release quality gates for a voice agent covering scenario pass rate, escalation safety, identity verification, latency and fallback behaviour, with a clear go or no go decision and rollback note.

Built December 2026 as a Prosper AI Excellence Fellowship AI Product Management preparation project.

## Data note
Synthetic data only. No real patient, member, customer or call data is used anywhere in this project, and no production system is connected.

## Run
```bash
python3 main.py
make test
```

## What it shows
- Product thinking for conversational AI phone agents in United States healthcare operations
- Measurable quality, guardrails and escalation thinking rather than demo only output
- Clear ownership, acceptance criteria and validation metrics for shipping with engineering and operations

See ARCHITECTURE.md for design notes and config.json for thresholds.
