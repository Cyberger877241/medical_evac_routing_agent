# Mock database (Apollo built-in mock DB) — all data fictional, all sources MOCKED

The agent uses Apollo-1's **built-in mock database tool** (`apollo mockdb`), hosted per agent. Writes made
during a conversation go to that conversation's private overlay; the seed never changes.

## Rebuild it
```powershell
cd agent
apollo mockdb provision           # once; then store the runtime key in the vault as MOCKDB_TOKEN (never print it)
python ../mockdb/build_mockdb.py  # creates collections, seeds rows, creates endpoints
```
`python mockdb/build_mockdb.py --dump` only rewrites the JSON files in `mockdb/seed/` for review.

## Collections and what the seed covers (87 rows)
| Collection | Key fields | Seed rows cover |
|---|---|---|
| `incidents` (2) | incident_id, sector | INC-A surge (2 free platforms), INC-B mixed services |
| `evac_requests` (23) | request_id, incident_id, seq, sector, patient/care-record/sticker refs, service_context, condition_category, clinician_precedence(_2) + authors, waited_minutes, distance_km, needs_team, needed_level, first_choice_facility, pickup_site, plan_status | normal path (EV-1001), conflict (1003), CCATT-only (1005), expired lot (1006), ID mismatch (1007), feed down (1009), facility full (1010), Routine→Urgent bump (1011/1012), provisional (1013), no free surgical team (1014), unknown context (1015), INC-A and INC-B queues incl. a tie |
| `platforms` (18) | platform_id, call_sign, type, team, sector, status, free_in_minutes, lot_id, assigned_request, assigned_tier, last_known_status/at | free and busy platforms per sector; one CCATT; busy surgical team |
| `platform_feed` (17) | platform_id, feed_status, reported_at | every platform except **HELO-19** (the dependency that fails on purpose) |
| `facilities` (6) | facility_id, role_level, accepting, beds_free, distance_km | full Role 2 Bravo, closer-but-incapable Role 1 Echo, Role 3s |
| `supply_lots` (20) | lot_id, item_code, verification, expiry_date (relative), handling_rule ("DoDI 6430.02 shelf-life and verified-data checks") | verified lots, **expired LOT-503**, unverified LOT-504, swap lot LOT-510 |
| `movement_plans` (1) | plan_id, request_id, precedence, basis, table_version, clinician_confirmation, platform, facility, route, lot, supply_action, id_check, data_basis, rank_key, released_by, plan_status, note | one historical plan; the agent appends here |

## Endpoints (18)
Reads: `get-request`, `get-incident`, `get-incident-queue`, `get-free-platforms`, `get-next-free`,
`match-platform`, `next-platform`, `bump-platform`, `get-platform-feed`, `get-facility`, `alt-facility`,
`get-lot`, `swap-lot`. Writes: `insert-plan`, `assign-platform`, `set-request-status`, `requeue-request`.
Test helper (not used by the agent): `restore-feed` (puts HELO-19's feed back in one conversation's overlay).
Full specs: `endpoints.json`; schema: `schema.json`.
