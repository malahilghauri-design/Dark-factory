# Dark Factory

A reusable three-agent coding factory for the Dark Factory Hackathon (Starfield Labs x BAND, 14-21 Dec 2026).

Official page checked 13 Dec 2026: https://starfieldlabs.ai/ai-hackathons/dark-factory-hackathon
The task is still shown as secret there, to be revealed about 2 days before kick-off. Kick-off Q&A 14 Dec 17:00 UTC (22:00 PKT). Submissions close 21 Dec 17:00 UTC (22:00 PKT).

## Agents
1. Planner: breaks any job into stages, acceptance checks, risks.
2. Builder: implements smallest working version, runs it.
3. Checker: independently tests, reviews, reports defects, blocks release until checks pass.

Mandates in mandates/ are generic and reusable for any project. Task detail goes only in the job brief pasted into the BAND room, never in mandates.

## Run placeholder service
python3 app/main.py
Then open http://localhost:8000/health

## Submission needs
Public GitHub repo, mandate files, FACTORY.md, BAND room export, video up to 5 minutes with room recording, PDF presentation, service builds/runs from clean container with no outbound network.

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
