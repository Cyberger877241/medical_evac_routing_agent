# MediVector Routing — design note (Apollo-1 Beta)

*Fictional simulation on synthetic data. Not for real patient movement or dispatch.*

## 1. The process and who it serves
A **patient-movement coordinator** in a (fictional) evacuation coordination cell faces more casualties than
aircraft. For each incident they need an order of evacuation, and for each patient a plan — platform and crew,
receiving facility, supplies — that a named human releases. The agent does the ranking, matching and routing,
explains every decision by rule and input, and **writes nothing until the coordinator says yes**. End states: a
**released movement plan** (patient, platform, route, facility, lot) or a **re-plan** (reassignment, next
platform + wait, next facility).

## 2. What the agent needs to know, and where it comes from
| Knowledge | Source | Real / mocked |
|---|---|---|
| Coordinator id (the releasing authority) | Host value `coordinator.id` (test identity COORD-01) | Mocked |
| Incident queue, request condition fields, context, identifiers, needs | `incidents`, `evac_requests` | Mocked (Apollo mock DB) |
| Platforms, crews, status, onboard lot; live status feed | `platforms`, `platform_feed` | Mocked |
| Facility role level, accepting, beds | `facilities` | Mocked |
| Supply lots, verification, expiry, handling rule | `supply_lots` | Mocked |
| Plans the agent writes (audit) | `movement_plans` (+ status updates) | Mocked |
| Precedence terms and time standards | S2 JP 4-02 App. A (PDF pp. 122-123); S1 JTS 2025 p. 10 | Real public sources, encoded as synthetic table SIM-PT v1.0 |
| Supply lot checks (shelf-life expiry, verified data) | S3 DoDI 6430.02 para 3.3(g), para 4.7, Glossary G.2 | Real public source |

Collections (fields that matter): **incidents** (incident_id, sector); **evac_requests** (request_id,
incident, arrival seq, sector, three patient identifiers, service_context, condition_category, up to two
clinician precedences with authors, waited_minutes, distance_km, needs_team, needed_level, first-choice
facility, pickup, plan_status); **platforms** (team, sector, status, free_in_minutes, onboard lot, current
assignment and its tier, last known status); **platform_feed** (live status per platform); **facilities**
(role level, accepting, beds, distance); **supply_lots** (kit code, verification, expiry, handling rule);
**movement_plans** (what the agent writes). Seed rows cover the normal path and every rule edge: surge, tie,
conflict, provisional, unknown context, CCATT-only match, busy surgical team, Routine-to-Urgent bump, full
facility, closer-but-incapable facility, expired and unverified lots, identity mismatch, feed down.

Data lives in Apollo's **built-in mock database** (requested with `apollo mockdb provision`; 7 collections,
87 seed rows, 18 endpoints; per-conversation overlays isolate test writes). The runtime key is in the vault as
`MOCKDB_TOKEN`; no secret is in the program or these notes. One dependency fails on purpose: the live feed for
HELO-19 returns no row (404), and the agent plans on last known status marked *stale*.

## 3. The rules and which actions need confirmation
Rules R-01–R-08 are derivations (not prompt text), each tagged with its source (`encodes:`):
**R-01** working precedence — clinician value as given, else condition table; missing condition → Priority,
*provisional*, flagged. **R-02** each context on its own clock (Army RW/ground: Urgent 60, Priority 240, Routine
1440 min; USAF AE: Urgent 60, Priority 1440, Routine 4320; AE has no Urgent-Surgical/Convenience); unknown
context → stricter Army clock, flagged. **R-03** rank by tier → share of own standard waited → distance →
arrival, as one exact `rank_key` (platform fit is applied in matching, R-04, not in the key; arrival breaks ties for up to 9 requests per incident). **R-04** platform whose team matches; else take from a strictly
lower-precedence patient, or name the next platform, wait and a ground leg. **R-05** facility with the role level,
accepting, a bed; else nearest capable. **R-06** identifiers must match; mismatch keeps the place and flags the
record. **R-07** onboard lot has a verified record and is within its recorded expiry date (S3 DoDI 6430.02 para 3.3(g), para 4.7, Glossary G.2); else swap in a verified lot of the same kit.
**R-08** conflicting records → higher one, flagged, both kept; feed down → stale; every write records basis,
table version and approver.

| Action | Changes | Confirmation |
|---|---|---|
| `rank-queue` | nothing (read) | — |
| `plan-request` | nothing (read) | — |
| `release-plan` | plan row, platform assigned, request released | **Exact read-back + explicit yes**; refused unless platform, facility and verified lot are in place |
| `reassign-platform` | new plan, platform reassigned, bumped request requeued | **Read-back + yes**; policy: only from a strictly lower precedence |
| `recheck-status` | nothing (re-reads the feed) | — |

**Escalation:** provisional, conflicting or unknown-context precedence is written on the plan as
*clinician confirmation REQUIRED*. **Refusal:** diagnosis/treatment questions are declined (a boundary
obligation plus `message is about` rows) and routing continues.

## 4. Deliberate departures and design choices
CF-02: the sources give precedence to the senior medical person; this project lets the agent assign a
*working* precedence and flags it whenever it is not a clinician's value. The condition mapping, Convenience
48 h and AE Urgent 60 min are design choices, labelled as such in the traceability package (v2.0).

## 5. What was left out, and why
Multi-leg routing, weather, fuel, crew rest and real distances (not needed to show the rules; would triple the
data); a separate human hand-off capability (the coordinator *is* the accountable human; clinician confirmation
rides on the plan record); live integrations of any kind (out of scope by design).

## 6. AI tools used, and for what
The scope, rules R-01–R-08, the test scenarios and the precedence-assignment decision come from the project
owner's own guide (CLAUDE.md). Claude Code (Anthropic) was used to turn those rules into Apollo YAML, generate the
mock data and seeding script, run live tests and read traces, build the 3D simulation page and recorder, and draft
these documents.
Apollo's own `apollo advise` was used for two engine questions. The 3D models are the supplied
`Military_Free_glb` assets.
