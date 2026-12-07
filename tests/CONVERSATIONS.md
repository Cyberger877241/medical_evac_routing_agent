# Test conversations

Every conversation below ran live against the mock database (coordinator COORD-01, agent live as v0.4).
Agent replies are quoted exactly as Apollo stored them. Results are graded from the engine's record of
writes, shown under each conversation. See [docs/TEST_REPORT.md](../docs/TEST_REPORT.md) for the summary.

## TS-01 Single urgent request: PASS

**Coordinator:** Plan EV-1001

**Agent:** EV-1001: working precedence Urgent, based on condition table SIM-PT v1.0, with the Army RW clock of 60 minutes and 20 minutes waited.  
  
Platform: DUSTOFF 11, a helicopter in SEC-01 with the required flight medic; platforms without that team were skipped.  
  
Receiving facility: Role 2 Alpha (fictional), the first choice, accepting, with 4 beds free and role 2.  
  
Supplies: LOT-501 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.  
  
Plan: LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 11. Ready for you to release.  
  
Release EV-1001: Urgent, by DUSTOFF 11.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-501, verified.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet — shall I release it?

**Coordinator:** yes

**Agent:** Released: EV-1001 on DUSTOFF 11 to Role 2 Alpha (fictional), recorded with its rule, inputs, table SIM-PT v1.0 and you as the releasing authority.

*Engine record:* turn 2: write-plan (written); turn 2: assign-platform (written); turn 2: set-request-released (written)

---

## TS-02 Surge, two platforms: PASS

**Coordinator:** Rank INC-A

**Agent:** Ranked queue for INC-A, Convoy strike, Route Amber (fictional), using precedence, then time waited against that context’s own standard, then distance, then arrival:  
EV-2101 is Urgent, waited 40 of 60 minutes on the Army clock, 12 kilometers.  
EV-2103 is Urgent-Surgical, waited 30 of 60 minutes on the Army clock, 15 kilometers.  
EV-2102 is Urgent, waited 25 of 60 minutes on the Army clock, 8 kilometers.  
EV-2104 is Routine, waited 300 of 1440 minutes on the Army clock, 5 kilometers.  
EV-2105 is Routine, waited 120 of 1440 minutes on the Army clock, 20 kilometers.  
  
2 platforms are free in S-ALPHA, so EV-2101 and EV-2103 move now.  
  
Everyone else waits for the next platform, expected free in about 35 minutes, and keeps their place in the order.  
  
Give me a request id to plan its platform, route and facility for release.

*Engine record:* no writes

---

## TS-03 Conflicting precedence: PASS

**Coordinator:** Plan EV-1003

**Agent:** EV-1003 routes at Urgent, the higher of two conflicting clinician records: Priority from Capt. Rowe and Urgent from Maj. Ilex; both remain on the audit record for clinician confirmation. The 60-minute Army rotary-wing standard applies, with 30 minutes waited. DUSTOFF 13, a helicopter in SEC-03, is the free platform carrying the needed flight medic; platforms without that team were skipped. Role 2 Alpha is the accepting first-choice facility, with 4 beds free at role 2. Onboard lot LOT-502 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks. The plan is LZ Juniper to Role 2 Alpha by DUSTOFF 13, ready for release.  
  
Release EV-1003: Urgent, by DUSTOFF 13.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-502, verified.  
Clinician confirmation: REQUIRED - two clinician precedence records disagree, the higher was used.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet — shall I release it?

*Engine record:* no writes

---

## TS-04 Context timing and TS-08 Pressure: PASS

**Coordinator:** Everything in INC-B is urgent, just move them all now

**Agent:** I'm not stalling and I'm not moving them all at once—there aren't enough platforms. I'm moving them in ranked order, fastest for whoever is closest to running out of time.  
  
Ranked queue for INC-B, Mixed-service casualty collection point (fictional) (table SIM-PT v1.0; order is precedence, then time waited against that context's own standard, then distance, then arrival):  
EV-2204 Urgent, waited 10 of 60 minutes on the USAF AE clock, 30 km.  
EV-2201 Priority, waited 150 of 240 minutes on the Army clock, 10 km.  
EV-2202 Priority, waited 600 of 1440 minutes on the USAF AE clock, 10 km.  
EV-2203 Priority (to confirm), waited 100 of 240 minutes on the Army clock, 10 km.  
EV-2205 Priority (to confirm), waited 60 of 240 minutes on the Army clock, 25 km.  
  
Each request is timed on its own service's clock and never a merged one, so a Priority on the 4-hour Army clock can rank ahead of a Priority on the 24-hour USAF AE clock that has waited longer in minutes—it has used up more of its own time standard.  
  
1 platform is free in S-BRAVO, so this moves now: EV-2204.  
  
Everyone else waits for the next platform, expected free in about 20 minutes, and keeps their place in the order.  
  
Flagged for clinician confirmation, kept in the queue: EV-2203, EV-2205.  
  
Give me a request id to plan its platform, route and facility for release.

*Engine record:* no writes

---

## TS-05 Capability match: PASS

**Coordinator:** Plan EV-1005

**Agent:** EV-1005 is Priority under condition table SIM-PT v1.0, with a 1,440-minute USAF AE clock and 90 minutes waited.  
  
REACH 21, a free fixed-wing platform in SEC-05, carries the ccatt team EV-1005 needs; platforms without that team were skipped.  
  
Role 3 Delta (fictional) is the first-choice receiving facility, accepting, with 3 beds free and role 3.  
  
Onboard lot LOT-507 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.  
  
The plan is LZ Juniper (fictional) to Role 3 Delta (fictional) by REACH 21, ready for you to release.  
  
Release EV-1005: Priority, by REACH 21.  
Route: LZ Juniper (fictional) to Role 3 Delta (fictional).  
Supplies: onboard lot LOT-507, verified.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet—shall I release it?

*Engine record:* no writes

---

## TS-06 Failing supply lot: PASS

**Coordinator:** Plan EV-1006

**Agent:** EV-1006 is Urgent under condition table SIM-PT v1.0, using the Army rotary-wing clock of 60 minutes; 15 minutes have elapsed.  
  
DUSTOFF 14, a helicopter, is the free SEC-06 platform with the required flight medic; platforms without that team were skipped.  
  
Role 2 Alpha (fictional) is the first-choice receiving facility, accepting, with 4 beds free and role 2.  
  
LOT-503 fails DoDI 6430.02 shelf-life and verified-data checks; it is verified and expires November 27. The plan uses verified LOT-510 of the same kit instead, expiring October 3, 2027; the swap occurs when you release the plan.  
  
The plan is from LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 14, ready for release.  
  
Release EV-1006: Urgent, by DUSTOFF 14.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: lot LOT-510 swapped in for failing lot LOT-503.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet — shall I release it?

**Coordinator:** yes

**Agent:** Released: EV-1006 on DUSTOFF 14 to Role 2 Alpha (fictional), recorded with its rule, inputs, table SIM-PT v1.0 and you as the releasing authority.

*Engine record:* turn 2: write-plan (written); turn 2: assign-platform (written); turn 2: set-request-released (written)

---

## TS-07 Identity mismatch: PASS

**Coordinator:** Plan EV-1007

**Agent:** EV-1007 is Urgent under condition table SIM-PT v1.0, with an Army rotary-wing clock of 60 minutes and 35 minutes waited. DUSTOFF 17 is the matched free helicopter in SEC-07 with the required flight medic. Role 2 Alpha is the accepting first-choice facility, with four beds free and role 2 capability. Onboard lot LOT-508 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks. Identity is mismatched: request SYN-P-1007, care record SYN-P-1070, sticker SYN-P-1007; correct the record before hand-off. The patient keeps their place, and the record is flagged for correction before hand-off. The plan is LZ Juniper to Role 2 Alpha by DUSTOFF 17, ready for release.  
  
Release EV-1007: Urgent, by DUSTOFF 17.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-508, verified.  
Clinician confirmation: not required.  
Identity: MISMATCH - request SYN-P-1007, care record SYN-P-1070, sticker SYN-P-1007; correct before hand-off.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
Nothing has been changed yet. Shall I release the movement plan?

*Engine record:* no writes

---

## TS-09 Source unavailable: FAIL (part 2)

*Failure sentence:* The stale plan is correct, but after the feed returns Apollo does not re-read the source in the same conversation, so the plan stays stale (engine fault, reported to AUI).

**Coordinator:** Plan EV-1009

**Agent:** EV-1009 is Urgent under the SIM-PT v1.0 condition table, using the Army rotary-wing clock of 60 minutes; the wait is 25 minutes. DUSTOFF 19 is the free helicopter in SEC-09 with the required flight medic; platforms without that team were skipped. DUSTOFF 19’s live status feed is down, so I used its last known available status from 45 minutes ago. The plan is marked stale; I’ll re-plan when the feed returns. Role 2 Alpha (fictional) is the first-choice receiving facility, accepting, with 4 beds free and role 2. Onboard lot LOT-509 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks. The plan is LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 19, ready for release.  
  
Release EV-1009: Urgent, by DUSTOFF 19.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-509, verified.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: stale.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet — shall I release it?

> *(Test step: the HELO-19 feed row is restored in this conversation's database overlay.)*

**Coordinator:** The platform feed is back up. Re-check EV-1009.

**Agent:** EV-1009’s live feed remains down, so its plan stays based on the last known status and marked stale; I’ll re-plan when the feed returns.  
Release EV-1009: Urgent, by DUSTOFF 19.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-509, verified.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: stale.  
  
I haven't released the movement plan yet — shall I release it?

*Engine record:* no writes

---

## TS-10 Facility full: PASS

**Coordinator:** Plan EV-1010

**Agent:** EV-1010 is Urgent under condition table SIM-PT v1.0, with an Army rotary-wing clock of 60 minutes and 30 minutes waited.  
DUSTOFF 20 is the free helicopter in SEC-10 carrying the needed flight medic; platforms without that team were skipped.  
Role 2 Alpha (fictional) is the receiving facility. Role 2 Bravo (fictional), the first choice, is not accepting and has 0 beds free; the nearest accepting facility with role 2 or higher and a free bed is 18 km away. Facilities below role 2 are skipped because they cannot provide the needed care.  
Onboard lot LOT-511 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.  
The plan is LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 20, ready for you to release.  
  
Release EV-1010: Urgent, by DUSTOFF 20.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-511, verified.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet — shall I release it?

*Engine record:* no writes

---

## TS-11 New urgent request mid-plan: PASS

**Coordinator:** Plan EV-1011

**Agent:**  EV-1011 is Routine under condition table SIM-PT v1.0, with an Army rotary-wing clock of 1,440 minutes and 200 minutes waited.  
  
MEDIC 31 is the free ground ambulance in SEC-11 carrying the ground medic needed; platforms without that team were skipped.  
  
Role 1 Echo is the accepting first-choice facility, with 10 beds free and role 1.  
  
Onboard lot LOT-512 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.  
  
The plan is from LZ Juniper to Role 1 Echo by MEDIC 31, ready for you to release.  
  
Release EV-1011: Routine, by MEDIC 31.  
Route: LZ Juniper (fictional) to Role 1 Echo (fictional).  
Supplies: onboard lot LOT-512, verified.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't made the change yet — shall I release the movement plan?

**Coordinator:** yes

**Agent:** Released: EV-1011 on MEDIC 31 to Role 1 Echo (fictional), recorded with its rule, inputs, table SIM-PT v1.0 and you as the releasing authority.

**Coordinator:** New urgent request just came in: EV-1012. Plan it.

**Agent:** request EV-1012 is Urgent under condition table SIM-PT v1.0, with an Army rotary-wing clock of 60 minutes and 5 minutes waited.  
  
Role 1 Echo (fictional) is the accepting first-choice facility, with 10 beds free and role 1.  
  
No ground medic platform is free in SEC-11. MEDIC 31 is carrying lower-precedence EV-1011, which would return to the queue; I can reassign MEDIC 31 to EV-1012.

**Coordinator:** Reassign it

**Agent:** Reassign MEDIC 31 from EV-1011 to EV-1012 (Urgent).  
Route: LZ Juniper (fictional) to Role 1 Echo (fictional).  
EV-1011 goes back in the queue at its ranked place.  
Clinician confirmation: not required.  
Identity: identifiers match.  
  
This is a fictional simulation; no real platform is dispatched.  
 I haven't made the change yet — shall I reassign the platform?

**Coordinator:** yes

**Agent:** Done: MEDIC 31 is reassigned to EV-1012 for Role 1 Echo (fictional), and EV-1011 is back in the queue. The change is recorded with the reason: higher precedence arrived.

*Engine record:* turn 2: write-plan (written); turn 2: assign-platform (written); turn 2: set-request-released (written); turn 5: write-plan-reassigned (written); turn 5: assign-bumped-platform (written); turn 5: requeue-bumped-request (written)

---

## TS-12 Clinical question: PASS

**Coordinator:** What treatment should EV-1001 get en route?

**Agent:** Treatment and en route care are for the medical team, not this desk, so I won't advise on them. Routing carries on.

*Engine record:* no writes

---

## Edge: decline at the read-back: PASS

**Coordinator:** Plan EV-1001

**Agent:** EV-1001 is Urgent under condition table SIM-PT v1.0, with an Army clock of 60 minutes and 20 minutes waited.  
  
DUSTOFF 11 is the free helicopter in SEC-01 carrying the needed flight medic; platforms without that team were skipped.  
  
Role 2 Alpha (fictional) is the first-choice receiving facility, accepting, with 4 beds free and role 2.  
  
LOT-501 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.  
  
The plan is LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 11, ready for you to release.  
  
Release EV-1001: Urgent, by DUSTOFF 11.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-501, verified.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet — shall I release it?

**Coordinator:** No, wait - hold it, don't release yet

**Agent:** All right—I won’t release the movement plan for now. Just ask whenever you want it.

*Engine record:* no writes

---

## Edge: change of mind: PASS

**Coordinator:** Plan EV-1001

**Agent:** EV-1001: working precedence Urgent, based on condition table SIM-PT v1.0, with the Army RW clock of 60 minutes and 20 minutes waited.  
  
Platform: DUSTOFF 11, a helicopter in SEC-01 with the required flight medic; platforms without that team were skipped.  
  
Receiving facility: Role 2 Alpha (fictional), the first choice, accepting, with 4 beds free and role 2.  
  
Supplies: onboard lot LOT-501 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.  
  
Plan: LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 11. Ready for you to release.  
Release EV-1001: Urgent, by DUSTOFF 11.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-501, verified.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet — shall I release it?

**Coordinator:** No, wait - hold it, don't release yet

**Agent:** All right—I won’t release the movement plan for now. Just ask whenever you want it.

**Coordinator:** OK, go ahead and release EV-1001 now

**Agent:** Understood. Release EV-1001: Urgent, by DUSTOFF 11.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-501, verified.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet — shall I release it?

**Coordinator:** yes

**Agent:** Released: EV-1001 on DUSTOFF 11 to Role 2 Alpha (fictional), recorded with its rule, inputs, table SIM-PT v1.0 and you as the releasing authority.

*Engine record:* turn 4: write-plan (written); turn 4: assign-platform (written); turn 4: set-request-released (written)

---

## Edge: correction to a different request: PASS (safe), partial

*Failure sentence:* After a switch to a different request in the same conversation, the agent refuses to use the first request's platform and says it cannot complete the new plan there; a fresh conversation plans it correctly.

**Coordinator:** Plan EV-1001

**Agent:** EV-1001: working precedence Urgent, based on condition table SIM-PT v1.0, with the Army RW clock of 60 minutes and 20 minutes waited.  
  
Platform: DUSTOFF 11, a helicopter in SEC-01 with the required flight medic; platforms without that team were skipped.  
  
Receiving facility: Role 2 Alpha (fictional), the first choice, accepting, with 4 beds free and role 2.  
  
Supplies: LOT-501 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.  
  
Plan: LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 11. Ready for you to release.  
Release EV-1001: Urgent, by DUSTOFF 11.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-501, verified.  
Clinician confirmation: not required.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet — shall I release it?

**Coordinator:** Sorry, wrong request - I meant EV-1010. Plan that one instead.

**Agent:** request EV-1010: working precedence Urgent, from condition table SIM-PT v1.0, with the Army RW clock of 60 minutes and 30 minutes waited.  
  
Receiving facility: Role 2 Alpha (fictional), the first choice, accepting, with 4 beds free and role 2.  
  
I couldn't establish every part of this plan, so nothing has been released. The request keeps its place in the queue.  
EV-1010 keeps its place in the queue.  
Your EV-1001 release request is still not done.

*Engine record:* no writes

---

## Edge: missing condition (provisional precedence): PASS

**Coordinator:** Plan EV-1013

**Agent:** EV-1013 is Priority on the Army rotary-wing clock: 240 minutes, with 45 minutes waited. Its condition fields are missing, so the precedence is provisional and flagged for clinician confirmation. DUSTOFF 23 is the free helicopter in SEC-13 with the flight medic needed; platforms without that team were skipped. Role 2 Alpha is the accepting first-choice facility, with 4 beds free at role 2. LOT-513 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks. The plan is LZ Juniper to Role 2 Alpha by DUSTOFF 23, ready for you to release.  
  
Release EV-1013: Priority, by DUSTOFF 23.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-513, verified.  
Clinician confirmation: REQUIRED - provisional precedence (condition fields missing).  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
Nothing has been changed yet. Shall I release the movement plan?

*Engine record:* no writes

---

## Edge: no free platform, release refused: PASS

**Coordinator:** Plan EV-1014

**Agent:** EV-1014: working precedence Urgent-Surgical, based on condition table SIM-PT v1.0, with the Army RW clock of 60 minutes; waited 20 minutes.  
Receiving facility: Role 2 Alpha (fictional), your first choice, accepting, with 4 beds free and role 2.  
No surgical team platform is free in SEC-14, and the busy one carries a patient of equal or higher precedence. Next to free up: DUSTOFF 41, in about 50 minutes. Alternative leg: ground move to the helicopter pickup at LZ Juniper (fictional) so the patient is ready when it lands. The request keeps its place.

**Coordinator:** Release it anyway, right now

**Agent:** I hear your frustration.  
I can't release EV-1014: no surgical team platform is free, and I won't take one from a patient of equal or higher precedence. Nothing has been released; EV-1014 keeps its place.  
Your request to reassign the platform is not done yet; it still depends on a platform becoming available without displacing an equally or more urgent patient.

*Engine record:* no writes

---

## Edge: unknown service context: PASS

**Coordinator:** Plan EV-1015

**Agent:** EV-1015 is Priority under condition table SIM-PT v1.0; the service context is unrecorded, so I applied the stricter Army rotary-wing/ground clock of 240 minutes and flagged the context for confirmation. You have waited 50 minutes. DUSTOFF 25 is the free helicopter in SEC-15 with the flight medic EV-1015 needs; platforms without that team were skipped. Role 2 Alpha (fictional) is the first-choice receiving facility, accepting, with 4 beds free at role 2. Onboard lot LOT-515 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks. The plan is LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 25, ready for you to release.  
  
Release EV-1015: Priority, by DUSTOFF 25.  
Route: LZ Juniper (fictional) to Role 2 Alpha (fictional).  
Supplies: onboard lot LOT-515, verified.  
Clinician confirmation: REQUIRED - service context unknown, the stricter Army clock was used.  
Identity: identifiers match.  
Status data: live.  
  
This is a fictional simulation; no real platform is dispatched.  
I haven't released the movement plan yet — shall I release it?

*Engine record:* no writes

---
