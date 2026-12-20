# Traces
One JSON line per handoff in traces/run-log.jsonl: timestamp, seat, stage, action, requirements in scope, evidence path, verdict, tokens, cost_usd, latency_s.
A claim with no trace line is rejected by the Verifier. The BAND room export, when the account exists, is saved beside this file unchanged. Local dry runs are labelled local-dry-run and are never presented as BAND runs.
