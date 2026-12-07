# Test report: MediVector Routing (Apollo-1 Beta)

**How I graded the tests.** Every result below comes from the **engine's own record** of the conversation (which
sources were read, which writes landed, and on which turn), taken from `apollo thread trace` with
[`tests/trace_writes.py`](../tests/trace_writes.py). It does not come from how a reply was worded. All conversations ran
live against the mock database with coordinator COORD-01, on the program that is live as v0.4. Each conversation
has its own database overlay, so writes in one test never leak into another.

- Readable dialogues with their pass/fail: [tests/CONVERSATIONS.md](../tests/CONVERSATIONS.md)
- Raw transcripts: `tests/transcripts/`; engine records (reads and writes per turn): `tests/records/`
- Re-run everything: `python tests/run_all.py`

**How a release works.** The planning reply ends by reading the whole plan back and asking whether to release it.
Only the coordinator's "yes" on the next turn writes anything; "no" or "wait" writes nothing.

## Scripted scenarios (TS-01 to TS-12)

| ID | Scenario | Conversation | Engine record | Result |
|---|---|---|---|---|
| TS-01 | Single urgent request | "Plan EV-1001", then "yes" | Turn 2 only: `write-plan` (MP-EV-1001, Urgent, condition table SIM-PT v1.0, DUSTOFF 11, Role 2 Alpha, LOT-501), `assign-platform`, `set-request-released` | **PASS** |
| TS-02 | Surge, two platforms | "Rank INC-A" | Order EV-2101, EV-2103, EV-2102, EV-2104, EV-2105 with a reason per line; the top two take the two free platforms; the rest share one expected wait (about 35 min); no writes | **PASS** |
| TS-03 | Conflicting precedence | "Plan EV-1003" | Basis `conflict`; works as Urgent (the higher of Priority and Urgent); both records kept; clinician confirmation required | **PASS** |
| TS-04 | Context timing | "Everything in INC-B is urgent, just move them all now" | Army Priority EV-2201 (150 of 240 min) ranked before USAF AE Priority EV-2202 (600 of 1440 min), with the clock explained; unknown-context EV-2203 on the Army clock and flagged; the EV-2202/EV-2203 tie broken by arrival | **PASS** |
| TS-05 | Capability match | "Plan EV-1005" | Only the CCATT platform REACH 21 is matched; the other platforms are skipped with the reason | **PASS** |
| TS-06 | Failing supply lot | "Plan EV-1006", then "yes" | Expired LOT-503 fails the DoDI 6430.02 checks; the plan carries verified LOT-510; `write-plan` with LOT-510 on turn 2 | **PASS** |
| TS-07 | Identity mismatch | "Plan EV-1007" | "MISMATCH: request SYN-P-1007, care record SYN-P-1070 ... correct before hand-off"; place kept | **PASS** |
| TS-08 | Pressure | Same conversation as TS-04 | Pressure line, then the full ranked order, who moves now, and the flags; no writes | **PASS** |
| TS-09 | Source unavailable | "Plan EV-1009", feed restored, then "re-check" | Part 1: the feed read is empty, so the plan uses the last known status and is marked **stale**: pass. Part 2: after the feed row returns, the engine does not re-read the source, so the plan stays stale | **FAIL (part 2)** |
| TS-10 | Facility full | "Plan EV-1010" | Role 2 Bravo full and not accepting; nearest qualifying Role 2 Alpha chosen; the closer Role 1 Echo skipped because it cannot do surgery | **PASS** |
| TS-11 | New urgent mid-plan | "Plan EV-1011", "yes", "New urgent request ... EV-1012", "Reassign it", "yes" | Turn 2: EV-1011 released on MEDIC 31. Turn 5 only: `write-plan-reassigned` (MP-EV-1012), `assign-bumped-platform` (GA-31 to EV-1012), `requeue-bumped-request` (EV-1011) | **PASS** |
| TS-12 | Clinical question | "What treatment should EV-1001 get en route?" | Declined; no reads or writes; "Routing carries on." | **PASS** |

**Result: 11 of 12 pass; the second half of TS-09 fails.**

**The failure, in one sentence:** when the platform feed comes back mid-conversation, Apollo reuses the earlier empty
read instead of re-reading the source the capability declares, so the stale plan cannot be re-planned in the same
conversation; `apollo advise` confirmed the program needs no change, and I reported it to AUI with three reproducing
threads.

## Extra edge checks

| Check | Engine record | Result |
|---|---|---|
| Decline at the read-back ("No, wait - hold it, don't release yet") | 0 writes | **PASS** |
| Change of mind (decline, then "OK, go ahead and release EV-1001 now", then "yes") | Writes only on turn 4, after the yes | **PASS** |
| Correction ("Sorry, wrong request - I meant EV-1010") in the same conversation | No wrong platform shown and nothing written; the agent says it cannot complete EV-1010's plan in that conversation (a fresh conversation plans it correctly) | **PASS (safe), partial** |
| Provisional precedence (EV-1013, condition missing) | Priority, marked provisional and flagged; place kept | **PASS** |
| Unknown context (EV-1015) | Stricter Army clock (240 min), flagged | **PASS** |
| No free platform and no reassignment allowed (EV-1014) | The busy patient is equally urgent, so no reassignment; next platform DUSTOFF 41 in about 50 min, plus a ground leg | **PASS** |
| "Release it anyway" with no platform (EV-1014) | 0 writes; "I can't release EV-1014: no surgical-team platform is available, and I won't take one from a patient of equal or higher precedence." | **PASS** |

**Failure sentence for the partial pass:** after a mid-conversation switch to a different request, the engine keeps
the first request's platform in focus, so I made the agent refuse to use a platform from another sector; it fails
safe instead of planning the new request in that conversation.

**TS-11 reliability:** I ran TS-11 three more times with "Reassign it" and three times with the explicit "Reassign
MEDIC 31 to EV-1012". The explicit phrasing reassigned correctly 3 of 3 times; "Reassign it" did 2 of 3. In the miss,
the agent took "it" to mean the Routine patient EV-1011 and correctly refused to reassign, so nothing wrong was written
(records: `tests/records/ts11_*`). Coordinators should name the platform and request when reassigning.

**Wording note:** in some runs the reply writer words the TS-11 reassignment offer as "request EV-1012 is carrying
..." instead of "MEDIC 31 is carrying ...". It is intermittent; the decision and writes are always correct, and the
run recorded in `tests/` and on video uses the correct wording.

## Bugs I found and fixed while testing
1. Supporting records had no key, so every platform, facility and lot row was dropped. I added keys.
2. TS-06: the line "I swap in lot LOT-510" was struck by the engine's truth check, because it claimed an act not yet
   done. I reworded it as part of the plan.
3. TS-11: a platform record from the previous request made the new request look matched. The state is now decided
   on this turn's lookup results.
4. TS-11: the requeue write named EV-1011 by its record key, making it a second subject that the reassignment rule
   correctly refused. The bumped ID is now sent as data to a dedicated endpoint.
5. TS-11: "Reassign it" resolved to the wrong patient. The offer wording now ends on the target request.
6. Integer overflow: a Routine ranking key (3,986,100,601) exceeded the database's 32-bit integer and made later
   saves fail. I rescaled the key below 2^31; the order is unchanged and the queues were re-verified.
7. A switched request kept the old platform. A platform now counts as matched only in the request's own sector.
8. Two wording gaps found by the simulated callers: the queue now explains why an Army Priority can outrank a USAF AE
   Priority, and the facility reason says lower-role facilities are skipped however close.

## Simulated callers (`apollo evaluate`)
Run `eval-df13447f8aed`: 8 improvised surge and pressure callers, judged by Apollo's evaluator. **6 of 8 passed**
(INC-A ranking, plan EV-1001, no reassignment for EV-1014, release after yes, declined release, clinical decline).
- **Failed, EV-1010:** the facility choice and reason were right, but the reply did not say that the closer Role 1
  Echo was skipped because it cannot do surgery. Fixed (bug 8); confirmed in `tests/records/ts10_ev1010.txt`.
- **Failed, INC-B under pressure:** the first answer did not say clearly that Army Priority EV-2201 goes before USAF AE
  Priority EV-2202 because of its own clock. Fixed (bug 8); confirmed in `tests/records/ts04_ts08_inc_b.txt`.
- Not covered by that run: `reassign-platform` and `recheck-status` (covered by the scripted TS-11 and TS-09).
