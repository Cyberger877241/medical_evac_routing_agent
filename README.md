# MediVector Routing — start here

**What it is, in one sentence:** an Apollo-1 agent that helps a patient-movement coordinator decide, during a
casualty surge, **who is evacuated first, on which aircraft or vehicle, to which hospital** — and that only
acts after the coordinator says **yes**.

> Everything here is **fictional**. No real patients, units, hospitals or aircraft. It is a demo built for the
> Apollo-1 Beta take-home, not a dispatch system.

---

## The 60-second version

1. The coordinator types an **incident id** (`INC-A`) → the agent **ranks the whole queue** and says who takes
   the free aircraft now and how long the rest wait.
2. The coordinator types a **request id** (`EV-1001`) → the agent builds a **movement plan**: precedence, aircraft
   and crew, hospital, supplies, identity check — each with the rule that decided it.
3. The coordinator says **"release it"** → the agent **reads the plan back**. Only after **"yes"** does it write
   the plan to the (mock) database.
4. If something goes wrong (hospital full, expired supply kit, no aircraft free, two doctors disagree, a data
   feed is down) the agent **keeps going** with the next-best safe option and says why.
5. If asked a medical question ("what treatment?") it **declines** and keeps routing.

## Where things are

| Folder / file | What's inside | Open it when you want to… |
|---|---|---|
| `agent/` | The Apollo-1 agent (program in `agent/bundle/src/`, spec + decisions in `agent/bundle/build/`) | see or change the agent |
| `mockdb/` | Fake database: seed data, endpoint definitions, the script that builds it ([mockdb/README.md](mockdb/README.md)) | see what data the agent uses |
| `simulation/` | The 3D split-screen simulation and its recorder ([simulation/README.md](simulation/README.md)) | watch it, or re-record the video |
| `tests/` | `run_all.py` (re-runs every scenario), `transcripts/` (each conversation), `records/` (the engine's reads and writes per turn), `traces/` (raw traces from debugging) | check how tests were graded |
| `docs/DESIGN_NOTE.md` | The 2-page design note for the submission | understand the design |
| `docs/TEST_REPORT.md` | Every test, pass/fail, with a sentence on each failure | see what works |
| `docs/NEXT_WEEK_AND_PLATFORM_FEEDBACK.md` | What to build next + Apollo-1 feedback | plan next steps |
| `docs/CRITERIA_MAP.md` | How the agent meets the brief's 8 criteria | check the grading criteria |
| `Medical_Transport_Source_Policy_Traceability.pdf` | v2.0: sources → rules → agent behaviour, conflicts, limits | see where each rule comes from |

## The rules in plain words (R-01 … R-08)

| Rule | Plain words |
|---|---|
| R-01 Precedence | Use the doctor's precedence if there is one; otherwise work it out from the request's condition field using table **SIM-PT v1.0**. Missing info → mark it *provisional* and ask a clinician to confirm. |
| R-02 Separate clocks | Army helicopter/ground and Air Force aeromedical flights have **different time limits**. Never mix them. Unknown → use the stricter one and flag it. |
| R-03 Ranking | Order by urgency, then *how much of its own time limit a patient has already used*, then distance, then who asked first. Every place has a reason. |
| R-04 Aircraft / vehicle | Only send a platform whose crew matches what the patient needs. None free → take one from a less urgent patient (with a yes), or say when the next one frees up and suggest a ground leg. |
| R-05 Hospital | Only a hospital that can treat the patient, has a bed and is accepting. Full → the nearest one that can. |
| R-06 Identity | Request, care record and wrist sticker IDs must match. If not, keep the patient's place but flag the record before hand-off. |
| R-07 Supplies | Never send an expired or unverified kit; swap in a verified one. |
| R-08 Conflicts & audit | Two doctors disagree → use the higher one and flag. Data feed down → plan on last known data, mark *stale*. Every release is recorded with who approved it. |

## How to run things

```powershell
# talk to the agent (from the agent folder; needs `apollo login` once)
cd agent
apollo chat "Rank INC-A" --local . --var coordinator.id=COORD-01
```

```powershell
# re-run every test scenario and save transcripts + engine records (from the project root)
python tests/run_all.py
```

```powershell
# watch the 3D simulation in your browser
python -m http.server 8765
# then open http://127.0.0.1:8765/simulation/index.html
```

The recorded video is `simulation/MediVector_simulation.mp4` (left: the real chat with the agent, right: the 3D scene acting it out).

## Status (06 Dec 2026)

- Agent on **Apollo-1 Beta**, version **v0.4** is **live**.
- **11 of 12** scripted scenarios pass, plus 6 extra edge checks; TS-09's second half fails because of an Apollo engine fault that was reported. Every conversation and its engine record is in `tests/transcripts/` and `tests/records/`. Details in [docs/TEST_REPORT.md](docs/TEST_REPORT.md).
