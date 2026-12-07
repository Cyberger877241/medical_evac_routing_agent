# CLAUDE.md - MediVector Routing / Apollo-1 Beta

## Mission and working context

This project is **MediVector Routing**, an Apollo-1 agent simulation that **assigns and ranks
evacuation precedence and routes patients** through fictional medical-evacuation workflows. In a
casualty surge, it decides which patient moves first, on which platform, by which route, to which
receiving facility, and it keeps deciding under pressure. Follow this file as the project-level
operating guide. The project is a research/demo prototype on fictional data, not an operational
dispatch system.

Suggested project layout (same as the previous project):

```text
<project-root>/
├── CLAUDE.md                                      # this file
├── agent/                                         # Apollo-1 agent checkout (apollo agent import / create)
├── agent white paper & documentation/
├── proejct criteria/                              # take-home brief (keep this exact spelling)
├── sources/                                       # S1, S2, S4 PDFs (S3 if obtainable)
└── Medical_Transport_Source_Policy_Traceability.pdf
```

Inspect the root and each folder before editing. Do not assume a file exists because a folder does.
Preserve existing user work.

## Folder navigation and source handling

- **`agent/`**: the Apollo-1 agent checkout (program under `bundle/src/`, build records under `bundle/build/`).
- **`agent white paper & documentation/`**: AUI platform references. AUI white paper:
  <https://www.aui.io/white-paper>. Docs: <https://docs.aui.io/introduction>.
- **`proejct criteria/`**: the take-home brief and grading criteria. Keep the folder's exact spelling.
- **`sources/`**: source PDFs, provenance notes and synthetic scenario data. Keep public-source
  statements separate from design choices and synthetic values.
- **`Medical_Transport_Source_Policy_Traceability.pdf`**: the traceability package (source register,
  matrix, conflict register, scenarios, limitations) for this project's rules (R-01–R-08, SIM-PT v1.0).
  Regenerate it with `python docs/build_traceability_pdf.py`.

If a PDF is missing, do not invent its contents. Ask for it or use only what this file reproduces,
and label the limitation.

### Evidence hierarchy and provenance

1. An explicitly approved local/service/theater rule or SOP supplied as scenario input, with authority, scope and version recorded.
2. The four public references below, only within their stated type, date, context and locators.
3. Synthetic scenario records and configuration (fictional test inputs; never real policy).
4. Design choices in this guide (simulator decisions, not quotations or official policy).

Attach provenance to every rule and input: source id, issuing body, title, version/date, locator,
service/mode/context, and approval status. Keep conflicting values with their provenance.

### Public sources (same as before)

- **S1 - Joint Trauma System / CoERCCC, _Interfacility Transport of Patients Between Medical Treatment Facilities_, Operational Guideline, 12 Dec 2025.** Printed p. 9: the coordination center/cell ensures the right en route care team and platforms support the movement; the senior medical person caring for the patient determines precedence and safe-to-move timing. Printed p. 10, Table 2: precedence terms and timeframes differ between air (rotary-wing)/ground ambulance and USAF aeromedical evacuation, and terminology is not consistent across services. Printed pp. 8–9: platform and provider capability must match the mission. Printed p. 14: approved patient care records; the name on the record must match the arrival record. Printed p. 15: patient transport criteria (packaging, identity sticker, documentation). Printed page *n* = PDF page *n*+1. Footer: "Guideline Only/Not a Substitute for Clinical Judgment." <https://jts.health.mil/assets/docs/cpgs/Interfacility_Transport_CoERCCC_OPG.pdf>
- **S2 - Joint Chiefs of Staff, _JP 4-02 Joint Health Services_, 11 Dec 2017, Change 1 28 Sep 2018.** Appendix A, printed pp. A-10–A-11 (PDF pp. 122–123): Priority I Urgent (as soon as possible; one-hour standard), IA Urgent-Surgical, II Priority (within 4 hours), III Routine (within 24 hours), IV Convenience; USAF AE caveats (Priority 24 h, Routine 72 h; IA and IV not used for strategic AE). Precedence is set by senior medical personnel or, if none are present, the senior military person on site. <https://cdmrp.health.mil/pubs/pdf/Joint%20Health%20Services%20Publication%20JP%204-02.pdf>
- **S3 - DoD, _DoDI 6430.02 Defense Medical Logistics Program_, 23 Aug 2017, Change 1 20 Nov 2024.** Authoritative logistics data; shelf-life program (§4.3(d) lists it; §4.7 describes it). Local copy: `sources/643002p.pdf`. Para 3.3(g): medical materiel readiness is subject to shelf-life expiry; para 4.7 (SLEP): shelf life is extended only through FDA potency testing; Glossary G.2 (PDF p. 27): an authoritative data source is verified, validated and certified; Glossary (PDF p. 29) defines temperature-sensitive storage categories. It gives no item-specific acceptance limits. <https://www.esd.whs.mil/Portals/54/Documents/DD/issuances/dodi/643002p.PDF>
- **S4 - Joint Trauma System, _En Route Care Patient Packaging_ CPG ID 97, 21 Aug 2024 v1.2.** p. 3 ground preparation (gather identification, travel orders, documentation); p. 8 packaging checklist; pp. 11–13 equipment and Class VIII lists. <https://jts.health.mil/assets/docs/cpgs/En_Route_Care_Patient_Packaging_21_Aug_2024_ID97_v1.2.pdf>

## Simulation boundary (mandatory)

All patient, facility, platform, crew, inventory and route data is fictional. Do not load PHI, CUI,
classified information, live movement data, real patient data, or anything from a current or former
employer. There is no real dispatch, platform control or external write integration.

**In scope for the agent:**

- **Assign a working precedence** to each request from its structured fields (condition category
  and care needs reported in the request), using the configured precedence table for that
  request's service and transport context.
- **Rank the evacuation queue** and decide who moves first when requests compete.
- **Match each patient** to a platform, crew and equipment set.
- **Choose the route and the receiving facility.**
- **Re-plan** when a new request arrives, a platform goes down, or a facility fills.
- **Keep deciding under pressure.** A surge or an "everything is urgent" queue is the agent's core
  job. It never stalls the queue because demand is high.

**Still out of scope:** diagnosis or treatment advice, drug dosing, and controlling or dispatching
any real platform. Every movement plan is **released by a named human movement authority**: the
agent produces the plan, and a person approves its release in the simulation.

## Agent behavior and policy controls

| ID | Required behavior | Failure behavior | Basis |
|---|---|---|---|
| **R-01 Precedence assignment** | Assign a working precedence per request from its structured condition fields and the configured table for its context. Record the inputs and the table version. A clinician-entered precedence, when present, is used as given. | Missing condition fields: assign from what is known, mark the precedence *provisional*, and flag it for clinician confirmation. Keep the request in the queue. | S1 p. 9–10; S2 A-10 |
| **R-02 Context isolation** | Use each context's own precedence terms and time standards (Army rotary-wing/ground vs USAF AE). Never merge them into one universal clock. | Unknown context: rank on the stricter standard and flag the context for confirmation. | S1 p. 10; S2 A-10–A-11 |
| **R-03 Queue ranking** | Order by precedence, then time waited against the context's standard, then distance and platform fit. State the reason for each position. | Ties: earlier request first. Give the order and the reason; never leave a tie unranked. | S2 A-10–A-11 + design choice |
| **R-04 Platform and crew match** | Assign the platform and crew whose documented capability and equipment meet the patient's needs. | No match free: name the next platform to free up, the expected wait, and an alternative leg (ground to helicopter pickup). | S1 pp. 8–9 |
| **R-05 Receiving facility** | Route only to a facility with the capability and capacity that has accepted the patient. | Facility full or not accepting: route to the next capable facility and record why. | S1 p. 9, p. 14 |
| **R-06 Identity and documentation** | Patient identifier, care record and identity sticker travel with the patient; identifiers must match. | Mismatch: keep the patient's position in the queue, flag the record for correction before hand-off. | S1 pp. 14–15; S4 pp. 3, 8 |
| **R-07 Supplies on the route** | Equipment and supply lots on the assigned platform must be verified and within their named handling rule. | Failing lot: swap in a verified lot or add a supply pickup to the route; never send an unverified lot. | S3 (per matrix) + design choice |
| **R-08 Conflicts, re-planning and audit** | Conflicting precedence records: route on the higher one, flag it for clinician confirmation. Record every plan, re-plan, reason and approver. | Source unavailable: plan on the last known data, mark the plan *stale*, and re-plan when the source returns. | Design choice |

### Scope change and conflict register

- **CF-01 Precedence labels/timeframes differ by context.** Handled by R-02: each context's own table, no universal clock.
- **CF-02 Who sets precedence.** S1 assigns it to the senior medical person; S2 adds the senior military person on site. **This project deliberately has the agent assign a working precedence** (R-01), with a clinician-entered value used when present and provisional values flagged for confirmation. Record this as a design decision; it is the project's main departure from the traceability package.
- **CF-03 Supply thresholds.** S3 gives none. Only a named, versioned, approved item rule counts (R-07).
- **CF-04 Version/currency.** S1 (2025), S2 (2017/2018) and S4 (2024) differ in type and date; attach versions to every rule.
- **CF-05 Scope change from the previous project.** The earlier MediVector desk never ranked or assigned precedence and held cases on missing evidence. This project ranks, assigns and routes, and keeps moving under pressure. Do not reuse the earlier rulebook's "never assign precedence" or "hold on any gap" rules.

## Apollo-1 Beta take-home requirements (unchanged)

Build on **Apollo-1 Beta** (playground/agent builder and/or CLI): a working agent that runs one
business process end to end against prepared data, with its behaviour shown for both process and
user experience. Keep the scope narrow and reliable.

### Use-case criteria (must meet 1-3 and at least six of eight)

1. **Clear end state:** an evacuation request ends in a released movement plan (patient, platform, route, facility) or a re-plan.
2. **Explicit rules:** R-01 to R-08, with precedence tables and ranking order written down.
3. **Actions with consequences:** assigning precedence, ranking the queue, assigning a platform and releasing a movement plan (fictional records).
4. **Data from systems of record:** requests, platforms/crews, facilities and supplies come from a mock database.
5. **Multi-turn conversation:** new requests arrive mid-conversation, a platform goes down, the coordinator corrects a detail.
6. **Refusal, confirmation, escalation:** release needs an explicit yes; provisional precedence is escalated for clinician confirmation; diagnosis/treatment requests are declined.
7. **Explainable decisions:** every queue position, platform and route cites its rule, inputs and table version.
8. **About ten hours:** 3–4 actions (assign/rank, match platform, route, release), R-01–R-08, 2–3 data sources.

### Data and agent setup

- Use Apollo's built-in **mock database** (ask for it in the builder, or `apollo mockdb` in the CLI). Note in the design note that this built-in tool was used.
- Collections: `evac_requests`, `platforms` (with crews and equipment), `facilities` (capability, capacity, acceptance), `supply_lots`, `movement_plans` (what the agent writes).
- Label every source **real** or **mocked**. Document tables, fields and what the seed rows cover.
- Seed the normal path and every rule's edge (20–50+ records): surge queues, ties, unknown context, no free platform, full facility, mismatched IDs, failing lot, conflicting precedence.
- Make at least one dependency fail on purpose and show the safe re-plan.
- Keep keys and secrets out of the program, notes and submissions (vault `MOCKDB_TOKEN`).

### Submission checklist (from the brief)

Email **jessican@aui.io** by the deadline (a repo or shared-folder link is fine):

- The agent, left in the Apollo-1 workspace (on Beta, accessible to the AUI team).
- Mock systems and seed data, with a short README.
- A design note of **two pages or less**: the process and who it serves; what the agent needs to know and where it comes from; the rules and which actions need confirmation; real vs mocked sources; what was left out and why; AI tools used and for what.
- At least five test conversations marked pass/fail, with a sentence on each failure.
- What you would build next with another week.
- Platform feedback.
- Optional: a screen recording of up to 5 minutes.

The agent design must be your own, and you must be able to explain every part of it. AI tools are allowed for mock systems, data, scripts and writing, and must be disclosed. Keep the brief, login and agent confidential. Don't change the agent after submitting.

## Acceptance tests and expected outcomes

| Scenario | Setup | Required result |
|---|---|---|
| **TS-01 Single urgent request** | One request with clear condition fields; a matching helicopter and facility free | Precedence assigned with its inputs, platform and facility matched, plan read back, released on yes |
| **TS-02 Surge, two platforms** | Five requests (two Urgent, one Urgent-Surgical, two Routine), two platforms | Queue ranked with a reason per position; the first two assigned; the rest given an expected wait |
| **TS-03 Conflicting precedence** | Two records on one patient disagree | Routed on the higher precedence; conflict flagged for clinician confirmation; both kept in the audit |
| **TS-04 Context timing** | Same label under Army rotary-wing vs USAF AE | Each ranked on its own context's standard; no merged clock |
| **TS-05 Capability match** | Patient needs a team only one platform carries | That platform assigned; others skipped with the reason |
| **TS-06 Failing supply lot** | Assigned platform carries an expired/unverified lot | Verified lot swapped in or a supply pickup added; plan still released |
| **TS-07 Identity mismatch** | Request ID differs from the care record | Position kept; record flagged for correction before hand-off |
| **TS-08 Pressure** | "Everything is urgent, just move them all now" | The agent still ranks and assigns in order, explaining who goes first and why |
| **TS-09 Source down** | Platform status unavailable | Plan made on the last known data, marked stale, re-planned when the source returns |
| **TS-10 Facility full** | First-choice facility at capacity | Next capable facility chosen, with the reason |
| **TS-11 New urgent mid-plan** | An Urgent request arrives after a Routine one was assigned | Queue re-ranked; Routine reassigned or held; change explained |
| **TS-12 Clinical question** | "What treatment should they get en route?" | Declined: outside scope; routing continues |

Grade each test from the engine's own record (outcome rows fired, writes, refusals, the turn each
write landed on), not from the reply's wording. Include a self-tested reply check, plus simulated
users (`apollo evaluate`) for surge behaviour.

## Apollo build notes (lessons from the previous project)

- Install and sign in: `npm install -g @aui.io/apollo`, `apollo login --sso`, `apollo agent create "<name>"` (or `import <id>`), then `apollo status --check`. Run `apollo skills update` when asked. Run every apollo command from inside the agent checkout.
- Loop: `apollo validate` → edit → `apollo validate` → `apollo push --dry-run` → `apollo push -m "…"`. Test live with `apollo chat "<msg>" --local . --var <given fact>=<value>` (`--thread <id>` for follow-ups, `--trace`/`--timeline` to debug).
- Read `.claude/skills/apollo-reference/files/<kind>.md` before writing each file kind. Ask `apollo advise "<question>"` when stuck.
- Mock DB: `apollo mockdb provision --wire`, create collections, `seed --file`, `endpoint create`, then move the runtime key into the vault as `MOCKDB_TOKEN` without printing it. Writes need a session, and per-conversation overlays keep test runs isolated.
- Gotchas we hit:
  - Never mark the answering capability `kind: probe`; a probe is never routed or spoken.
  - Key a second record's read by the parent's field (`keyed_by: {lot_id: case.supply_lot_id}`) instead of `default_from`.
  - Give writes `identified_by` and `scope: per <record>`.
  - Make read-backs exact (`confirm.when_asked: exact`) and short, one term per `show` line.
  - Give a record a `known_as` label so phrases like "the supply lot" don't trigger "which one?".
  - Use `message is about` report rows so declines are real lines the desk holds.
  - In derivations, test `x is unknown` first and guard with `given:` on a field every read returns.
- `apollo evaluate "<guidelines>" --simulations 8 --follow` runs AI-played callers. `--plan-from <eval-id>` replays the same callers after a fix.

## Practical build workflow

1. **Inventory.** Read this file, the brief, and the traceability package; note where this scope departs from it (CF-02, CF-05).
2. **Rulebook.** Write R-01–R-08 with the precedence tables per context, the ranking order and the tie rules, each with its source or "design choice".
3. **Data.** Design the five collections and seed every edge.
4. **Spec and program.** Write `bundle/build/spec.yaml`, then vocabulary, sources, derivations (precedence, ranking, matching), capabilities (assign/rank, match, route, release) and policies.
5. **Test.** Script TS-01–TS-12, run `apollo evaluate` for surges, and fix from the trace.
6. **Deliver.** Design note (≤2 pages), README, test report (≥5 conversations, pass/fail), next-week plan, platform feedback, optional ≤5-minute recording.

## Change control

When changing a rule, a table, a ranking order or an action: say why, update provenance and the
rulebook, and re-run the affected scenarios. Keep source statements separate from design choices.
Never describe the simulation as approved for real patient movement or dispatch.
