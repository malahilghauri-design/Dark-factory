# Claims ledger
| Claim | Evidence | Status |
| Mandates generic | tools/mandate_lint.py PASS | verified locally |
| Service starts clean | Dockerfile + tests | verify in container before submit |
| BAND room collaboration | room export + video | pending kick-off run |
| Separation of duties in mandates | tests/test_factory.py pass | verified locally 15 Dec |
| Mandate hash frozen | tools/evaluate.py output | verified locally 15 Dec |
| BAND collaboration | room export and video | not yet, needs account approval |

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
