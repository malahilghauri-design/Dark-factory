# Evaluation
Correctness over consistency. A check passing is not proof the app is right, so the Verifier plants faults and counts catches.
Baselines: B0 single agent self verifies. B1 builder writes own tests. P1 this factory, separation of duties, blind checker, verifier gate. Oracle: frozen checks written from the brief before code exists.
Local measured, 15 Dec 2026: mandate lint PASS generic. Factory tests pass. Planted faults 3 of 3 caught by the health contract check, small n, text contract only, labelled weak. It does not prove BAND performance.
Not yet measured: BAND room run, real task pass rate, cost per stage, rounds to accept. Those need the BAND account and are reported as not run, never as passed.
Stats rule for the real run: per stage pass rate with rounds, cost and latency from results/run-ledger.csv via tools/evaluate.py, fault catch rate with missed faults listed first.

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
