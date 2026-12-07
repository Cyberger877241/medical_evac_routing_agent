# How MediVector Routing meets the brief's criteria

The brief requires criteria **1, 2 and 3**, plus **at least six of the eight**. This agent clearly meets **seven**, and arguably all eight; the caveats are listed below.

| # | Criterion | Required? | How this agent meets it | Evidence |
|---|---|---|---|---|
| 1 | Clear end state | **Yes** | Every request ends in a **released movement plan** (patient, platform, route, facility, lot) or a **re-plan** (reassignment, next platform + wait, next facility). | TS-01, TS-06, TS-11 write records |
| 2 | Explicit rules | **Yes** | R-01–R-08 as derivations with `encodes:` tags; precedence table SIM-PT v1.0 per context; one exact ranking key; tie rule. | `agent/bundle/src/derivations.yaml`; traceability PDF §5 |
| 3 | Actions with consequences | **Yes** | Writes a movement plan, assigns a platform, marks the request released, reassigns a platform and requeues another patient. | `write-plan`, `assign-platform`, `set-request-released`, `write-plan-reassigned`, `assign-bumped-platform`, `requeue-bumped-request` |
| 4 | Data from systems of record | Optional ✔ | Requests, incidents, platforms, live feed, facilities and supply lots are fetched from the Apollo built-in mock database (7 collections, 87 rows). | `mockdb/`, `agent/bundle/src/sources.yaml` |
| 5 | Multi-turn conversations | Optional ✔ | Plan → read-back → yes; new urgent arrives after a release; coordinator declines a read-back. | TS-06, TS-11, decline check |
| 6 | Refusal, confirmation, escalation | Optional ✔ | **Confirmation:** exact read-back + explicit yes before any write. **Refusal:** treatment questions; bumping an equal/higher-precedence patient; releasing an incomplete plan. **Escalation:** provisional/conflicting/unknown-context precedence flagged for clinician confirmation on the plan record. | TS-12, TS-03, EV-1013, policies |
| 7 | Explainable decisions | Optional ✔ | Every queue line states precedence, clock, wait and distance; every plan states basis, table version, platform team, facility reason, supply action; the plan row stores them. | TS-02, TS-04, write-plan body |
| 8 | About ten hours | Optional (partly) | 4 core actions (rank, plan, release, reassign) plus a small re-check helper that does not yet work end to end (TS-09 part 2); 8 rules; one mock-DB system. Slightly above the brief's "2 to 4 actions". | `agent/bundle/src/capabilities/` |

**Score: 3 of 3 required + at least 4 of 5 optional = 7 of 8** (the brief needs 6).

Caveats, stated plainly:
- **#5 multi-turn:** shown by the read-back/yes flows, the change of mind (`edge_change_of_mind`) and the correction to a different request (`edge_correction`) in `tests/transcripts/`.
- **#6 escalation:** escalation is a *clinician confirmation REQUIRED* flag written on the plan record; nothing is routed to a separate person's queue.
- **#8 size:** five capabilities instead of four, and one of them is blocked by an engine fault.
