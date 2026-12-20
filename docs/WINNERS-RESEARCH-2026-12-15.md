# Dark Factory winners research, 15 Dec 2026

## Current event, verified
Starfield Labs x BAND, 14 to 21 Dec 2026, submissions close 21 Dec 17:00 UTC, 22:00 PKT. Prize pool USD 3,500: BAND overall 750, 500, 250 and Starfield small model 1,000, 600, 400. At least three coding agent seats in BAND Desktop, generic mandates with no task detail, public GitHub repo, FACTORY.md, room export, video up to 5 minutes including room recording, PDF, service builds and runs from clean container with no outbound network. Scoring reported as stages passed, app quality, agent collaboration and handoffs. A Starfield promo summary reports the live task named EXPOSURE, a backend for a fleet of machines identifying which software runs, which advisories hit it and what to patch today, with four pass or fail gates then Factory 25 percent, Exposure Score 30 percent, Agent Teamwork 25 percent, App 20 percent. Treat promo weights as reported, confirm on official page or kickoff recording before relying. Hand built code and coding to the tests are reported as disqualifying, so the factory must genuinely build it in the room.

## Past Dark Factory edition, the strongest signal
WeAreDevelopers x BAND, Sep to Oct 2026, 169 factory submissions, two tracks TableKeeper and Pocketful, four stages each. Winners: TableKeeper Midnight Workshop, Coord, GeekForge. Pocketful Nightshift, gheware, The Felt Five. BAND recap and lablab announcements converge on one line: not better models, not cleverer prompts, separation of duties.
- Midnight Workshop: five seats, one human message, all four stages, 121 minutes.
- Coord: builder does not test, verifier never reads code, only the gate accepts. That split caught a crash shipped checks missed.
- GeekForge: planner, builder, verifier, one dispatched message, no human input until final report.
- Nightshift: verifier writes tests before seeing code, all four stages under two and a half hours, same factory built the other track unchanged. Generic proof won.
- gheware: four seats, planted faults gating acceptance, caught all 36.
- The Felt Five, solo: six seats, cross audit, fault injection into its own test suite, caught 75 of 81 seeded faults while shipped checks caught 8. Same mandates built the other track 4 of 4.
Prior edition judging: Factory 50 percent generic reusable mandates, stages met spec, FACTORY.md enough to stand it up with seat setup, rationale, measured costs, catch and recover. App 25 percent coherent responsive UI, maintainable code. Teamwork 25 percent collaboration where review changed something, handoffs carried whole task, code traces to room, autonomy with dispatched task as only human input.

## Other agent hackathons
Microsoft AI Agents Hackathon 2025, 570 submissions, Best Overall RiskWise multi agent supply chain risk. Criteria innovation, impact, usability, solution quality, category alignment. Named agents with clear roles, sponsor tech central, documentation and architecture mattered.
UiPath AgentHack 2025 winners TrialIQ, AIdMe, Avalon agentic testing. Innovation, business impact, feasibility, completeness, presentation.
Starfield past winners Found in Translation, AI Brand Intel, kiwi video, MarkU: one clear user and problem, complete working demo, deployed, presentation and branding, sponsor tech genuinely central. Losing pattern generic chatbot, no user, sponsor bolted on, no evaluation.

## Judge taste, Ofer Mendelevitch
Head of Developer Relations at BAND. Coauthor FaithBench, NAACL 2025, hallucination benchmark with human expert ground truth where best detectors were near 50 percent on challenging samples. Vectara production RAG background. Inferred taste, labelled inference: evidence over claims, ground truth and frozen checks, honest negative results, failure recovery shown, reusable developer tooling, clear handoffs, measured cost. A factory that tests its own tests and reports missed faults fits this judge better than demo polish.

## What we changed locally 15 Dec
Four seats Planner, Builder, Checker, Verifier with hard separation: Planner never codes, Builder never writes own acceptance tests or self verifies, Checker writes black box checks before reading implementation, Verifier is only acceptance gate, freezes check hash, audits claims to artifacts, runs planted fault injection and reports caught and missed, cheapest model that passes with escalation only after recorded failures, five repair round cap, requirement numbering, handoff schema with evidence required. Added tools/evaluate.py for mandate hash, ledger scoring and fault catch rate, tests/test_factory.py. All tests pass, mandate lint PASS.
Not faked: no BAND account, seats, room export, video, PDF or submission exists yet. Kickoff 14 Dec was missed, task detail must be confirmed from official source at dispatch time and pasted only into room, never mandates.

## Sources
- https://www.band.ai/blog/agentic-software-development-hackathons-recap
- https://lablab.build/ai-hackathons/wearedevelopers-hackathon
- https://lablab.build/ai-hackathons/wearedevelopers-hackathon/nightshift/dark-factory-built-by-nightshift
- https://lablab.build/ai-hackathons/wearedevelopers-hackathon/the-felt-five/the-felt-five-a-factory-that-tests-its-own-tests
- https://microsoft.github.io/AI_Agents_Hackathon/
- https://www.uipath.com/community-blog/community-news/uipath-community-annual-global-hackathon-2025
- https://starfieldlabs.ai/ai-articles/winning-hackathon-projects
- https://aclanthology.org/2025.naacl-short.38.pdf
