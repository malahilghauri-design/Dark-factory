# Dark Factory, bolne wali brief
Ek line: chaar agents, Planner, Builder, Checker, Verifier, koi apna kaam khud verify nahi karta.
Numbers cold: 4 seats, 5 repair rounds max per stage, planted faults local 3 of 3 caught, chota n hai, mandate lint PASS, local cost USD 0.
Kyun: HackerRank mein code zip 30 mein se 3.6 mila kyunke orchestration dikhai nahi di. Yahan prompts, traces, evaluation aur usage sab files mein hain.
Limit sach: BAND room run abhi nahi hua, account approval chahiye. Local dry run ko BAND run nahi kehte.
Hard sawal: single agent kyun nahi? Agentless 2024 dikhata hai simple pipeline kabhi jeet ti hai, is liye baseline B0 single agent rakha hai aur cost compare hoga.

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
