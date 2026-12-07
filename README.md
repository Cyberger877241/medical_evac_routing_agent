# Medical Evacuation Routing Agent

[![MediVector Routing demo: chat with the Apollo-1 agent on the left, 3D simulation on the right](DEMO/thumbnail.jpg)](DEMO/MediVector%20Routing%20demo.mp4)

*Click the image to watch the demo video (about 4.5 minutes).*

**Executive Summary:** An Apollo-1 agent that helps a patient-movement coordinator decide, during a
casualty surge, **deciding who is evacuated first, on which aircraft or vehicle, to which hospital**, and that only
acts after a human coordinator says **yes**.

> Everything here is a demo. No real patients, units, hospitals or aircraft.

**Which agent to review:** in my Apollo workspace, review **"MediVector Routing"**, live version **v0.4**. The older
"Military Casualty Evacuation Agent" in the same workspace is an earlier project and is not part of this submission.

---

## The 60-second version

1. The coordinator types an **incident ID** (`INC-A`), and the agent **ranks the whole queue** and says who takes
   the free aircraft now and how long the rest wait.
2. The coordinator types a **request ID** (`EV-1001`), and the agent builds a **movement plan**: precedence, aircraft
   and crew, hospital, supplies and identity check, each with the rule that decided it. It ends by **reading the
   plan back** and asking whether to release it.
3. Only after the coordinator says **"yes"** does the agent write the plan to the (mock) database.
4. If something goes wrong (hospital full, expired supply kit, no aircraft free, two doctors disagree, a data feed
   is down), the agent **keeps going** with the next-best safe option and says why.
5. If asked a medical question ("what treatment?"), it **declines** and keeps routing.

## Checklist: where each submission item is

| Submission item | Where it is |
|---|---|
| The agent | Apollo workspace: "MediVector Routing", live v0.4 (program files in `agent/bundle/src/`) |
| Mock systems and seed data, with a README | `mockdb/` and [mockdb/README.md](mockdb/README.md) |
| Design note (two pages or less) | [docs/DESIGN_NOTE.md](docs/DESIGN_NOTE.md) |
| Test conversations, pass/fail, a sentence per failure | [docs/TEST_REPORT.md](docs/TEST_REPORT.md) and the readable dialogues in [tests/CONVERSATIONS.md](tests/CONVERSATIONS.md) |
| What I would build next with another week | [docs/NEXT_WEEK_AND_PLATFORM_FEEDBACK.md](docs/NEXT_WEEK_AND_PLATFORM_FEEDBACK.md) |
| Platform feedback | [docs/NEXT_WEEK_AND_PLATFORM_FEEDBACK.md](docs/NEXT_WEEK_AND_PLATFORM_FEEDBACK.md) |
| Screen recording (optional, under 5 minutes) | [`DEMO/MediVector_simulation_full.mp4`](DEMO/MediVector_simulation_full.mp4) (all 12 tests, about 4 min 20 s) |

## Other files

| Folder / file | What is inside |
|---|---|
| `Medical_Transport_Source_Policy_Traceability.pdf` | Sources, rules, agent behaviour, conflicts and limits, with page references |
| [docs/CRITERIA_MAP.md](docs/CRITERIA_MAP.md) | How the agent meets the eight use-case criteria |
| [docs/SOURCE_SUMMARIES.md](docs/SOURCE_SUMMARIES.md) | Plain-language summaries of the four source documents |
| `sources/` | The four public source PDFs (S1 to S4) |
| `DEMO/` | `MediVector Routing demo.mp4` (the narrated demo, about 4.5 min), `MediVector_simulation_full.mp4` (all 12 tests on split screen, about 4 min 20 s) and the README thumbnail |
| `simulation/` | The 3D split-screen simulation pages, recorder and part videos ([simulation/README.md](simulation/README.md)) |
| `tests/` | `run_all.py` (re-runs every scenario), `transcripts/` (each conversation as Apollo stored it), `records/` (the engine's reads and writes per turn) |
| `Military_Free_glb/` | The 3D model assets used in the simulation |

## The rules in plain words (R-01 to R-08)

| Rule | Plain words |
|---|---|
| R-01 Precedence | Use the doctor's precedence if there is one; otherwise work it out from the request's condition field using table **SIM-PT v1.0**. Missing information: mark it *provisional* and ask a clinician to confirm. |
| R-02 Separate clocks | Army helicopter/ground and Air Force aeromedical flights have **different time limits**. Never mix them. Unknown: use the stricter one and flag it. |
| R-03 Ranking | Order by urgency, then *how much of its own time limit a patient has already used*, then distance, then who asked first. Every place has a reason. |
| R-04 Aircraft or vehicle | Only send a platform whose crew matches what the patient needs. None free: take one from a less urgent patient (after a yes), or say when the next one frees up and suggest a ground leg. |
| R-05 Hospital | Only a hospital that can treat the patient, has a bed and is accepting. Full: the nearest one that can. |
| R-06 Identity | Request, care record and wrist sticker IDs must match. If not, keep the patient's place and flag the record before hand-off. |
| R-07 Supplies | The kit's record must be verified and the kit within its expiry date (DoDI 6430.02); otherwise swap in a verified kit. |
| R-08 Conflicts and audit | Two doctors disagree: use the higher one and flag it. Data feed down: plan on last known data and mark it *stale*. Every release is recorded with who approved it. |

## How to run things

```powershell
# talk to the agent (from the agent folder; needs `apollo login` once)
cd agent
apollo chat "Rank INC-A" --local . --var coordinator.id=COORD-01
```

```powershell
# re-run every test scenario and save transcripts and engine records (from the project root)
python tests/run_all.py
```

```powershell
# watch the 3D simulation in a browser, then open http://127.0.0.1:8765/simulation/index.html (Part 1) or index2.html (Part 2)
python -m http.server 8765
```

## Status

- The agent runs on **Apollo-1 Beta**; version **v0.4** is live.
- **11 of 12** scripted scenarios pass, plus 6 extra edge checks. The second half of TS-09 does not pass because of an
  Apollo engine fault, which I reported. Details: [docs/TEST_REPORT.md](docs/TEST_REPORT.md).
