# MediVector Routing: design note (Apollo-1 Beta)

*Fictional simulation on synthetic data. Not for real patient movement or dispatch.*

## 1. The process and who it serves
I have several years of experience in the defense industry working in data science and AI/ML. I chose medical
evacuation routing because it is an unexplored but badly needed use case for an Apollo-1 agent. In warfare, rules
and doctrine must be followed strictly while people work under constant pressure. An agent can apply those rules
every time without being stressed, and with every data source available to it at once, which a human coordinator
does not always have. I also followed the guidelines that AI companies have set for building in the defense
vertical: a human stays in charge of every decision. The agent does the groundwork and records each decision so it
can be explained to a military or government official later.

The agent serves a **patient-movement coordinator** in a (fictional) evacuation coordination cell who has more
casualties than aircraft. For each incident it ranks the evacuation queue; for each patient it builds a plan
(platform and crew, receiving facility, supplies, identity check) and explains every decision by rule and input.
**Nothing is written until the coordinator says yes.** The end state is a **released movement plan** (patient,
platform, route, facility, lot) or a **re-plan** (reassignment, next platform and wait, next facility).

## 2. What the agent needs to know, and where it comes from
| Knowledge | Source | Real / mocked |
|---|---|---|
| Coordinator ID (the releasing authority) | Host value `coordinator.id` (test identity COORD-01) | Mocked |
| Incident queue; request condition, service context, identifiers, needs | `incidents`, `evac_requests` | Mocked |
| Platforms, crews, status, onboard lot; live status feed | `platforms`, `platform_feed` | Mocked |
| Facility role level, accepting, beds | `facilities` | Mocked |
| Supply lots: verification, expiry, handling check | `supply_lots` | Mocked |
| Plans the agent writes (audit trail) | `movement_plans` plus status updates | Mocked |
| Precedence terms and time standards | S2 JP 4-02 App. A (PDF pp. 122-123); S1 JTS 2025 p. 10 | Real public sources, encoded as table SIM-PT v1.0 |
| Supply lot checks (shelf-life expiry, verified data) | S3 DoDI 6430.02 para 3.3(g), para 4.7, Glossary G.2 | Real public source |

I researched and selected the four public DoD and Joint Trauma System documents (S1 to S4) that the rules come from.
All data lives in Apollo's **built-in mock database** (requested with `apollo mockdb provision`): 7 collections,
87 seed rows and 18 endpoints, with a private overlay per conversation so test writes never leak. Collections:
**incidents** (incident, sector); **evac_requests** (request, arrival order, sector, three patient identifiers,
service context, condition category, up to two clinician precedences with authors, minutes waited, distance, needed
team and facility level, first-choice facility, status); **platforms** (team, sector, status, minutes to free,
onboard lot, current assignment, last known status); **platform_feed** (live status); **facilities** (role level,
accepting, beds, distance); **supply_lots** (kit, verification, expiry); **movement_plans** (what the agent writes).
Seed rows cover the normal path and every rule edge: surge, tie, conflicting records, missing condition, unknown
context, a CCATT-only match, a busy surgical team, a Routine-to-Urgent reassignment, a full facility, a closer
facility that cannot do surgery, expired and unverified lots, an identity mismatch, and a dead feed. That dead
feed is the dependency that fails on purpose: the feed for HELO-19 returns no row, and the agent plans on the last
known status and marks the plan *stale*. The runtime key sits in the Apollo vault as `MOCKDB_TOKEN`; no secret is in
the program or these notes.

## 3. The rules and which actions need confirmation
The rules are derivations in the program, not prompt text, and each is tagged with its source. **R-01:** use a
clinician's precedence as given; otherwise assign a working precedence from the condition table; a missing
condition gives Priority, marked *provisional* and flagged. **R-02:** each service keeps its own clock (Army
rotary-wing/ground: Urgent 60, Priority 240, Routine 1440 min; USAF AE: Urgent 60, Priority 1440, Routine 4320 min);
an unknown context gets the stricter Army clock and a flag. **R-03:** rank by tier, then the share of its own clock
already used, then distance, then arrival, as one exact number. **R-04:** match a platform whose crew fits; if none
is free, take one from a strictly lower-precedence patient, or name the next platform, the wait and a ground leg.
**R-05:** route only to a facility with the needed role level that is accepting and has a bed. **R-06:** request,
care record and sticker IDs must match; a mismatch keeps the patient's place and flags the record. **R-07:** the
onboard lot needs a verified record and must be within its recorded expiry date; otherwise a verified lot of the
same kit is swapped in. **R-08:** conflicting records route on the higher one, flagged, both kept; a dead source
gives a stale plan; every write records basis, table version and approver.

| Action | Changes | Confirmation |
|---|---|---|
| `rank-queue`, `plan-request`, `recheck-status` | nothing (reads only) | none |
| `release-plan` | plan row, platform assigned, request released | **read-back, then explicit yes**; never with a platform, facility or verified lot missing |
| `reassign-platform` | new plan, platform reassigned, other request requeued | **read-back, then explicit yes**; only from a strictly lower precedence |

**Escalation:** a provisional, conflicting or unknown-context precedence is written on the plan as *clinician
confirmation REQUIRED*. **Refusal:** diagnosis and treatment questions are declined and routing continues.

One rule is a deliberate design decision: the sources give precedence to the senior medical person, and I let the
agent assign a *working* precedence and flag it whenever it is not a clinician's value. The condition mapping,
the 48-hour Convenience clock and the 60-minute AE Urgent clock are design choices, labelled in the traceability PDF.

## 4. What I left out, and why
Multi-leg routing, weather, fuel, crew rest and real road distances: none is needed to show the rules, and each
would multiply the data. A separate hand-off capability: the coordinator is already the accountable human, and
clinician confirmation is carried on the plan record. Any live integration: out of scope by design.

## 5. AI tools used, and for what
I researched and selected the four DoD source documents and defined the scope, rules and test scenarios.
Claude Code (Anthropic) was used to turn those rules into Apollo YAML, generate the mock data and seeding script,
run the live tests and read the engine traces, build the 3D simulation and recorder, and draft these documents.
Apollo's own advisor (`apollo advise`) was used for two engine questions, and `apollo evaluate` for simulated
callers. The 3D models are the `Military_Free_glb` asset pack.
