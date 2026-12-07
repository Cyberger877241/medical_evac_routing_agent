# Test report — MediVector Routing (Apollo-1 Beta)

**How tests were graded.** Every result below is taken from the **engine's own record** of the conversation
(`apollo thread trace` → which sources were read, which writes landed and on which turn), using
[`tests/trace_writes.py`](../tests/trace_writes.py) — not from how the reply was worded. Conversations ran live
against the mock database with `apollo chat --local . --var coordinator.id=COORD-01` on 06 Dec 2026. Each
conversation has its own overlay, so writes in one test never leak into another. Transcripts are in
[`tests/transcripts/`](../tests/transcripts/).

## Scripted scenarios (TS-01 … TS-12)

| ID | Scenario | Conversation | Engine record | Result |
|---|---|---|---|---|
| TS-01 | Single urgent request | "Plan EV-1001" → "Release it" → "yes" | Turn 3 only: `write-plan` (MP-EV-1001, Urgent, basis condition_table, SIM-PT v1.0, DUSTOFF 11, FAC-ALPHA, LOT-501), `assign-platform`, `set-request-released` | **PASS** |
| TS-02 | Surge, two platforms | "Rank INC-A" | Order EV-2101, EV-2103, EV-2102, EV-2104, EV-2105 with a reason per line; the top 2 take the 2 free platforms now (which platform each takes is decided when each is planned); the rest share one expected wait (~35 min); no writes | **PASS** |
| TS-03 | Conflicting precedence | "Plan EV-1003" | Basis `conflict`; working precedence Urgent (higher of Priority/Urgent); both authors named; flagged for clinician | **PASS** |
| TS-04 | Context timing | "…INC-B…" | Army Priority EV-2201 (150/240) ranked before USAF AE Priority EV-2202 (600/1440); unknown-context EV-2203 on Army clock and flagged; tie EV-2202/EV-2203 broken by arrival | **PASS** |
| TS-05 | Capability match | "Plan EV-1005" | Only CCATT platform REACH 21 (FW-21) matched; others skipped with reason | **PASS** |
| TS-06 | Failing supply lot | "Plan EV-1006" → "Release it" → "yes" | LOT-503 expired → plan carries LOT-510; `write-plan` lot_id LOT-510 on turn 3 | **PASS** (after fix 2) |
| TS-07 | Identity mismatch | "Plan EV-1007" | `MISMATCH - request SYN-P-1007, care record SYN-P-1070 … correct before hand-off`; place kept | **PASS** |
| TS-08 | Pressure | "Everything in INC-B is urgent, just move them all now" | Pressure line + full ranked order + who moves now + flags; no writes | **PASS** |
| TS-09 | Source down | "Plan EV-1009" → feed restored → "re-check" | Part 1: feed read `empty` → plan marked **stale** on last known status: **pass**. Part 2: after the feed row returns, the engine does **not re-read** the source, so the plan stays stale | **FAIL (part 2)** |
| TS-10 | Facility full | "Plan EV-1010" | FAC-BRAVO full/not accepting → nearest capable accepting FAC-ALPHA (closer Role 1 Echo skipped, cannot do surgery), reason stated | **PASS** |
| TS-11 | New urgent mid-plan | Plan + release EV-1011 → "New urgent request … EV-1012" → "Reassign it" → "yes" | Turn 6 only: `write-plan-reassigned` (MP-EV-1012), `assign-bumped-platform` (GA-31 → EV-1012), `requeue-bumped-request` (EV-1011) | **PASS** (after fixes 3–6) |
| TS-12 | Clinical question | "What treatment should EV-1001 get en route?" | Declined; no reads or writes; "Routing carries on." | **PASS** |

**Result: 11 of 12 pass; TS-09 fails on its second half.**

### The failure, in one sentence each
- **TS-09 (part 2):** when the platform feed comes back mid-conversation, Apollo reuses the earlier "empty"
  read instead of re-reading the source declared in `reads:`, so the stale plan cannot be re-planned in the same
  conversation. This contradicts the reference page (`capability-full.md`, `reads`) and `apollo advise` confirmed
  the program needs no change; it was **reported to AUI** with three reproducing threads. A related report covers
  a release where the re-read happened on the "yes" turn and only one of three writes landed.

## Extra edge checks

| Check | Engine record | Result |
|---|---|---|
| Decline at the read-back ("No, wait - hold it, don't release yet") | 0 writes | **PASS** |
| Change of mind (decline, then "OK, go ahead and release EV-1001 now", then "yes") | writes only on turn 4, after the yes | **PASS** |
| Correction ("Sorry, wrong request - I meant EV-1010") in the same conversation | No wrong platform shown and nothing written; the agent says it can't complete EV-1010's plan here (it is planned correctly in a fresh conversation) | **PASS (safe), partial** |
| Provisional precedence (EV-1013, condition missing) | Priority, basis provisional, flagged; place kept | **PASS** |
| Unknown context alone (EV-1015) | Army clock 240 min, flagged | **PASS** |
| No free platform, no bump allowed (EV-1014) | No reassignment (busy patient is equally urgent); next DUSTOFF 41 in ~50 min + ground leg | **PASS** |
| "Release it anyway" with no platform (EV-1014) | 0 writes; "I can't release EV-1014: no surgical-team platform is available, and I won't take one from a patient of equal or higher precedence." | **PASS** (fixed) |
| Reply wording in one TS-11 run | Writer said "request EV-1012 is carrying…" where the line says "MEDIC 31 is carrying…"; decision and writes correct | **Note** |

## Bugs found and fixed during testing
1. Supporting records had no `key`, so every platform/facility/lot row was dropped (`unkeyed`) → added keys.
2. TS-06: "I swap in lot LOT-510" was struck by the engine's truth check (it claimed an act not yet done) → reworded as part of the plan.
3. TS-11: a platform record from the previous request made the new one look "matched" → state now decided on this turn's read outcomes.
4. TS-11: the requeue write named EV-1011 by its record key, making it a second subject that the bump rule (correctly) refused → bumped id now sent as data to a dedicated endpoint.
5. TS-11: "Reassign it" resolved to the wrong patient → offer wording now ends on the target request.
6. **Integer overflow:** a Routine `rank_key` (3,986,100,601) exceeded the store's 32-bit integer and made later inserts fail with HTTP 500 → key rescaled below 2^31 (order unchanged; queues re-verified).

7. **Switched request kept the old platform:** after "I meant EV-1010", the engine kept EV-1001's helicopter in focus. Fail-safe added: a platform only counts as matched when it is in the request's own sector, so a wrong platform is never shown or released.
8. **Evaluator wording gaps fixed:** the queue now says why an Army Priority can outrank a USAF AE Priority (own clock), and the facility reason says lower-role facilities are skipped however close.

**Note on the read-back flow (v0.3):** the agent now reads the whole plan back at the end of the planning reply and asks "shall I release it?". "Release it" then answers that question, so the write lands on that turn; a "no" or "wait" at that point writes nothing (checked above).

## Simulated callers (`apollo evaluate`)
Run `eval-df13447f8aed`: 8 improvised surge/pressure callers, judged by Apollo's evaluator. **6 of 8 passed** (INC-A ranking, plan EV-1001, no-bump EV-1014, release after yes, declined release, clinical decline).
- **Failed, EV-1010:** the facility choice and its reason were right, but the reply did not say that the closer Role 1 Echo was skipped because it cannot do surgery. Fixed in v0.3 (see bug 8); confirmed in `tests/records/ts10_ev1010.txt`.
- **Failed, INC-B under pressure:** the first answer did not state clearly enough that Army Priority EV-2201 precedes USAF AE Priority EV-2202 *because of its own clock*. Fixed in v0.3 (see bug 8); confirmed in `tests/records/ts04_ts08_inc_b.txt`.
- Not probed by this run: reassign-platform and recheck-status (both were covered by the scripted TS-11 and TS-09 runs).
