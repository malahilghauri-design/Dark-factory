# Factory design
Four seats, separation of duties, one human dispatch per stage, no human steering in the submitted run.
Planner decomposes into numbered requirements and frozen checks, never codes. Builder implements one stage, never writes its own acceptance tests, never self verifies. Checker writes black box checks from requirements before reading implementation, never fixes code. Verifier is the only acceptance gate, freezes check hash, audits claims to artifacts, runs planted fault injection in a throwaway copy, records cost latency tokens model and rounds, cheapest model that passes first.
Loop: Planner to Builder to Checker to Verifier. Defects return expected versus actual through Planner. Five repair rounds maximum per stage, then stage reported failed with evidence. Review must change something or the handoff says why it did not.
Evidence: every claim traces to room message, command, test output or file. Negative results and missed faults reported first. Run ledger in results/run-ledger.csv, scoring in tools/evaluate.py, mandate genericity in tools/mandate_lint.py.
Setup: create BAND account, install BAND Desktop, create four seats with mandates/planner.md builder.md checker.md verifier.md, connect small open weight models first for Starfield small model prize, dispatch task brief only in room, record room, export room, clean container no outbound network gate before handover.
Research basis: docs/WINNERS-RESEARCH-2026-12-15.md. Past winners converged on separation of duties, blind verifier tests, planted faults, generic proof on a second task, measured cost.

## ARGUS + PROOFCHAIN upgrade (17 Dec 2026, researched-project round)
Architect builds a requirements graph R1-R6, Builder implements, Red Team attacks
invariants (double booking, duplicate charge, negative balance, history wipe,
double refund, timezone shift), Verifier reconstructs expected behaviour
independently, Evidence Gate accepts only if every requirement links to an
independent check, output and decision. Local simulation only, no BAND run.
Measured: 6 planted faults. B0 self-verify catch 0.000, B1 builder-tests catch
0.000, ARGUS catch 1.000, false rejection on clean code 0. Simulated token cost
15,000 per stage for ARGUS vs 4,000 B0, labelled simulated, not BAND billing.
Honest limit: toy service, proves gate logic, not BAND teamwork or model quality.
Code tools/argus.py, results results/argus_results.json, traces traces/argus-traces.jsonl.
Judge view: matches winners pattern (separation of duties, blind verifier,
planted faults) and adds adversarial red team plus evidence graph, the gap
ordinary coordinator-coder-tester factories miss. Real BAND run still required.
