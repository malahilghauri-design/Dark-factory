# Dark Factory BAND setup pack, 20 Dec 2026

GO approved by Malahil on 20 Dec 2026. Nothing created, paid, pushed or submitted by this pack. No fake BAND run.

## Verified official edition, checked 20 Dec 2026

Official page: https://starfieldlabs.ai/ai-hackathons/dark-factory-hackathon

- Event: Dark Factory Hackathon, Starfield Labs x BAND, fully online, free, teams 1 to 6, anyone 18 or older.
- Build window: 14 to 21 Dec 2026.
- Deadline: Monday 21 Dec 2026, 17:00 UTC = 18:00 CET = **22:00 PKT**. Registration and submissions close then, editing locks.
- Task: **Exposure**, one service in 4 stages, same for every team. Backend tracking which software an organisation runs, which security advisories it is exposed to, and what to patch each day.
  - Stage 1: deployments, releases, advisories, scans, exposures with fix-by days, daily patch plan.
  - Stage 2: packages from four ecosystems, versioning, upgrades sharing a slot, browser dashboard.
  - Stage 3: dependent releases, exposures as they stood on an earlier day.
  - Stage 4: amended and withdrawn advisories, late scans, accepted risk, failed upgrades.
- Build stages in order. Any language. Judges build the Dockerfile and talk only over HTTP.
- Scoring after 4 gates: Factory 25%, Exposure score 30%, Agent Teamwork 25%, App 20%.
- Prizes: BAND 750 / 500 / 250 USD top three, Starfield 1000 / 600 / 400 USD. Participation certificate on submit.
- Participant guide in the challenge repo is the official rulebook. Open it from the official page link "Read the participant guide" before dispatch. Do not dispatch from this summary alone.

## Four gates, fail one and entry is not ranked

1. Roster lists 3 or more distinct BAND Desktop seats you set up, each mandate file named after the seat, starting with its `Harness:` and `Model:`.
2. Room log shows two of your own seats messaging each other by `@handle`, reply in each direction.
3. `stage-1/` builds and serves from a clean container by following its `RUN.md`.
4. Mandates generic, code written to spec not tests.

Disqualifiers: task detail in a mandate, hand-built code, code written to tests, missing repo file, credential-looking file, video not showing factory working in the room.

## Exact steps for Malahil, in order

### Step 1, GitHub repo, today
1. GitHub par new repository banao, name exactly `dark-factory`, Public, no README tick mat karo agar khali repo chahiye.
2. GitHub Settings, Applications, Muse GitHub App, Configure, repository access mein `dark-factory` add karo, Save.
3. Remy ko bolo: repo bana diya hai. Phir Remy push karega, secrets check karke. Tum password ya token chat mein mat bhejo.

### Step 2, Starfield registration, today
1. Official page kholo: https://starfieldlabs.ai/ai-hackathons/dark-factory-hackathon
2. Register now, sign in Google, GitHub ya email se khud karo. Password chat mein nahi.
3. Questions answer karo, event rules accept karo.
4. Go to your event hub, confirm Submit your project dikh raha hai. Abhi submit nahi karna.

### Step 3, BAND account and Desktop, today
1. BAND free account khud banao official page ke link se, app.band.ai. No card needed, free tier.
2. BAND Desktop download karo apne laptop ke liye, macOS, Windows ya Linux. Windows ho to WSL2.
3. CLI aur coding-agent plugin add karo, readiness checks run karo jab tak READY aaye.
4. Laptop par check: Python 3.12 or newer, Git, Docker running. Ye teeno harness ke liye lazmi hain.
5. Sign-in tum khud karogi. Koi password, API key ya card chat mein mat bhejo.

### Step 4, model access, free or cheap, no payment without your say
Official: all models allowed, open-weight focus, API or local. Own model access lazmi hai, BAND models nahi deta.

Options, cheapest first, verify live price and limits on the provider page before use:
1. **Groq free plan**: reported gpt-oss-120b, gpt-oss-20b, qwen3.8-27b free limits, no card to start. Rate limits tight hain, 8K tokens per minute reported, agent run slow ya ruk sakta hai. Pehle toy track par test karo.
2. **OpenRouter free variants**: reported 50 requests per day free tier. Ek agent session mein khatam ho sakta hai, sirf backup.
3. **OpenRouter cheap paid open-weight**: gpt-oss-120b, DeepSeek Flash, Qwen coder models bohat saste per million tokens reported Dec 2026. Sirf tumhari approval aur tumhare apne account se chhota credit, Remy payment nahi karega.
4. **Local model**: sirf agar laptop strong hai. Official warning, local model checks ke CPU se compete karta hai, timeout risk. Ollama install nahi karna, tumhari purani decision hai.
5. **Claude Code ya Codex harness** agar tumhare paas already access hai. Note: usage.json sirf in harnesses ko dikhata hai, doosre harness ka model, tokens, time aur spend FACTORY.md mein likhna hoga.

Recommendation: pehle Groq free se toy track. Agar rate limit run rok de, tabhi cheap OpenRouter credit ka faisla tum karogi. Builder seat ko sab se strong sasta coding model, Planner, Checker, Verifier ko chhota model.

### Step 5, seats and mandates, paste ready
Four seats banao, names exactly: `planner`, `builder`, `checker`, `verifier`.
Har seat ki mandate file ka naam seat jesa ho, aur file ki pehli lines ye hon, actual values bhar kar:
```
Harness: <actual harness name>
Model: <actual model name>
```
Us ke baad is repo ki mandate paste karo:
- `mandates/planner.md`, decomposition only, never codes.
- `mandates/builder.md`, implementation only, never own acceptance tests.
- `mandates/checker.md`, black-box checks before reading code, never fixes.
- `mandates/verifier.md`, only acceptance gate, planted faults, evidence audit.

Mandates mein Exposure, endpoint, field name ya error code bilkul mat likho. Task detail sirf room job brief mein jayegi. Global CLAUDE.md, AGENTS.md ya loaded skill bhi mandate ka hissa count hoti hai, un mein bhi task detail na ho.

Seat test: do seats ko `@handle` se message karo, dono taraf reply aana chahiye. Ye gate 2 hai.

### Step 6, toy track practice, today
1. Challenge repo official page se kholo, participant guide parho.
2. Toy track par full loop ek dafa: dispatch, handoff, room download, `python -m harness check`.
3. Practice runs judged nahi hotay, yahan steering allowed hai.
4. Agar toy loop fail ho, pehle setup fix karo. Submitted run fresh room se hoga.

### Step 7, submitted run, today or tomorrow morning
1. Fresh room, fresh result repo, saved agent memory empty.
2. Stage 1 spec dispatch karo, phir hands off. No hints, approvals, debugging ya reruns.
3. Stage khatam ho to next stage spec dispatch karo, order mein. Jitne stages complete hon, utne hi submit karo, stage-1 lazmi hai.
4. Room recording on rakho, video ke liye BAND room, ek handoff, aur result dikhna chahiye.
5. Har stage ke baad `python -m harness run --track exposure --stage N`, final check `--mode isolated`.
6. Code haath se mat likho aur tests dekh kar code mat banao, dono disqualify hain.

### Step 8, package repo
Public repo mein lazmi:
- `README.md`, team, track, repo kese parhen.
- `FACTORY.md`, seats, design choices, cost and time, bad work kese pakra. Is repo ki FACTORY.md ready hai, real run ke numbers baad mein bharne hain.
- `mandates/`, kam az kam 3 files, hamari 4 ready hain, Harness aur Model lines actual bharni hain.
- `room.json`, BAND console se full session download, unchanged.
- `usage.json`, `python -m harness usage` se.
- `stage-1/` lazmi, `stage-2/` to `stage-4/` sirf complete hon to. Har stage mein Dockerfile, `RUN.md`, source.
- API key, credential, .env bilkul nahi.
- Fresh clone par `python -m harness check` chalao. Stage-1 clean container, no outbound network, start hona chahiye.

Local ARGUS evidence, honest label ke sath: 6 planted faults, self-verify 0 of 6, ARGUS 6 of 6, clean code false rejection 0. Ye local simulation hai, BAND run nahi. FACTORY.md aur PDF mein aise hi likhna hai.

### Step 9, video, max 5 minutes, YouTube
Script plan:
- 0:00 to 0:30, factory kya hai, 4 seats, separation of duties.
- 0:30 to 2:30, BAND room recording, Planner to Builder handoff, Checker ya Verifier ne ek bad result pakra.
- 2:30 to 4:00, result service chalta hua, stage reached, harness check.
- 4:00 to 5:00, cost, time, honest limit, kya fail hua.
Slideshow nahi chalega, room working dikhna lazmi hai. Video YouTube par upload tum khud karogi, link submit form mein jayega.

### Step 10, PDF presentation, one file, max 50 MB
Slides plan:
1. Title, ARGUS plus ProofChain factory, team.
2. Factory design, 4 seats diagram.
3. Ek bad result jo factory ne pakra, evidence ke sath.
4. Stage reached, harness numbers, sirf real measured.
5. Cost and time, model spend.
6. Honest limits, local ARGUS simulation alag label, BAND run alag.
7. Repo aur video links.

### Step 11, submit, target Monday 21 Dec 18:00 PKT, deadline 22:00 PKT
Form mein lazmi:
- Project title, max 80 characters. Suggested: `ARGUS ProofChain: a factory that catches its own lies`
- Summary, max 280 characters.
- PDF presentation.
- YouTube video link, max 5 minutes.
- Public GitHub repo link.
Submit official page se: Register now, Go to your event hub, Submit your project. Deadline se pehle edit ho sakta hai. Confirmation screenshot le lena.

## Timeline from now
- Today 20 Dec: repo banao, Starfield register, BAND account and Desktop, model test, 4 seats, toy track, submitted run start.
- Tomorrow 21 Dec morning: run finish, harness isolated check, room.json, usage.json, repo package aur push.
- 21 Dec afternoon: video aur PDF.
- 21 Dec 18:00 PKT: submit. 22:00 PKT hard close, buffer rakho.

## Honest gaps right now
No BAND account, seats, room export, real run, video, PDF or public repo yet. Local mandates lint PASS, local tests pass, ARGUS local simulation ready. Agar BAND setup ya model access fail ho jaye, fake evidence submit nahi karna.
