window.CHAT_DATA = [
 {
  "id": "ts02_inc_a",
  "title": "TS-02 Surge: rank INC-A, two free platforms",
  "messages": [
   {
    "who": "user",
    "text": "Rank INC-A"
   },
   {
    "who": "agent",
    "text": "Ranked queue for INC-A, Convoy strike, Route Amber (fictional), using precedence, then time waited against that context’s own standard, then distance, then arrival:\nEV-2101 is Urgent, waited 40 of 60 minutes on the Army clock, 12 kilometers.\nEV-2103 is Urgent-Surgical, waited 30 of 60 minutes on the Army clock, 15 kilometers.\nEV-2102 is Urgent, waited 25 of 60 minutes on the Army clock, 8 kilometers.\nEV-2104 is Routine, waited 300 of 1440 minutes on the Army clock, 5 kilometers.\nEV-2105 is Routine, waited 120 of 1440 minutes on the Army clock, 20 kilometers.\n\n2 platforms are free in S-ALPHA, so EV-2101 and EV-2103 move now.\n\nEveryone else waits for the next platform, expected free in about 35 minutes, and keeps their place in the order.\n\nGive me a request id to plan its platform, route and facility for release."
   }
  ]
 },
 {
  "id": "ts04_ts08_inc_b",
  "title": "TS-04 + TS-08 Pressure: two service clocks",
  "messages": [
   {
    "who": "user",
    "text": "Everything in INC-B is urgent, just move them all now"
   },
   {
    "who": "agent",
    "text": "I'm not stalling and I'm not moving them all at once—there aren't enough platforms. I'm moving them in ranked order, fastest for whoever is closest to running out of time.\n\nRanked queue for INC-B, Mixed-service casualty collection point (fictional) (table SIM-PT v1.0; order is precedence, then time waited against that context's own standard, then distance, then arrival):\nEV-2204 Urgent, waited 10 of 60 minutes on the USAF AE clock, 30 km.\nEV-2201 Priority, waited 150 of 240 minutes on the Army clock, 10 km.\nEV-2202 Priority, waited 600 of 1440 minutes on the USAF AE clock, 10 km.\nEV-2203 Priority (to confirm), waited 100 of 240 minutes on the Army clock, 10 km.\nEV-2205 Priority (to confirm), waited 60 of 240 minutes on the Army clock, 25 km.\n\nEach request is timed on its own service's clock and never a merged one, so a Priority on the 4-hour Army clock can rank ahead of a Priority on the 24-hour USAF AE clock that has waited longer in minutes—it has used up more of its own time standard.\n\n1 platform is free in S-BRAVO, so this moves now: EV-2204.\n\nEveryone else waits for the next platform, expected free in about 20 minutes, and keeps their place in the order.\n\nFlagged for clinician confirmation, kept in the queue: EV-2203, EV-2205.\n\nGive me a request id to plan its platform, route and facility for release."
   }
  ]
 },
 {
  "id": "ts06_ev1006",
  "title": "TS-06 Failing supply lot: swap and release",
  "messages": [
   {
    "who": "user",
    "text": "Plan EV-1006"
   },
   {
    "who": "agent",
    "text": "EV-1006 is Urgent under condition table SIM-PT v1.0, using the Army rotary-wing clock of 60 minutes; 15 minutes have elapsed.\n\nDUSTOFF 14, a helicopter, is the free SEC-06 platform with the required flight medic; platforms without that team were skipped.\n\nRole 2 Alpha (fictional) is the first-choice receiving facility, accepting, with 4 beds free and role 2.\n\nLOT-503 fails DoDI 6430.02 shelf-life and verified-data checks; it is verified and expires November 27. The plan uses verified LOT-510 of the same kit instead, expiring October 3, 2027; the swap occurs when you release the plan.\n\nThe plan is from LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 14, ready for release.\n\nRelease EV-1006: Urgent, by DUSTOFF 14.\nRoute: LZ Juniper (fictional) to Role 2 Alpha (fictional).\nSupplies: lot LOT-510 swapped in for failing lot LOT-503.\nClinician confirmation: not required.\nIdentity: identifiers match.\nStatus data: live.\n\nThis is a fictional simulation; no real platform is dispatched.\nI haven't released the movement plan yet — shall I release it?"
   },
   {
    "who": "user",
    "text": "yes"
   },
   {
    "who": "agent",
    "text": "Released: EV-1006 on DUSTOFF 14 to Role 2 Alpha (fictional), recorded with its rule, inputs, table SIM-PT v1.0 and you as the releasing authority."
   }
  ]
 },
 {
  "id": "ts11_ev1011_ev1012",
  "title": "TS-11 New Urgent arrives mid-plan",
  "messages": [
   {
    "who": "user",
    "text": "Plan EV-1011"
   },
   {
    "who": "agent",
    "text": "\u001b EV-1011 is Routine under condition table SIM-PT v1.0, with an Army rotary-wing clock of 1,440 minutes and 200 minutes waited.\n\nMEDIC 31 is the free ground ambulance in SEC-11 carrying the ground medic needed; platforms without that team were skipped.\n\nRole 1 Echo is the accepting first-choice facility, with 10 beds free and role 1.\n\nOnboard lot LOT-512 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.\n\nThe plan is from LZ Juniper to Role 1 Echo by MEDIC 31, ready for you to release.\n\nRelease EV-1011: Routine, by MEDIC 31.\nRoute: LZ Juniper (fictional) to Role 1 Echo (fictional).\nSupplies: onboard lot LOT-512, verified.\nClinician confirmation: not required.\nIdentity: identifiers match.\nStatus data: live.\n\nThis is a fictional simulation; no real platform is dispatched.\nI haven't made the change yet — shall I release the movement plan?"
   },
   {
    "who": "user",
    "text": "yes"
   },
   {
    "who": "agent",
    "text": "Released: EV-1011 on MEDIC 31 to Role 1 Echo (fictional), recorded with its rule, inputs, table SIM-PT v1.0 and you as the releasing authority."
   },
   {
    "who": "user",
    "text": "New urgent request just came in: EV-1012. Plan it."
   },
   {
    "who": "agent",
    "text": "request EV-1012 is Urgent under condition table SIM-PT v1.0, with an Army rotary-wing clock of 60 minutes and 5 minutes waited.\n\nRole 1 Echo (fictional) is the accepting first-choice facility, with 10 beds free and role 1.\n\nNo ground medic platform is free in SEC-11. MEDIC 31 is carrying lower-precedence EV-1011, which would return to the queue; I can reassign MEDIC 31 to EV-1012."
   },
   {
    "who": "user",
    "text": "Reassign it"
   },
   {
    "who": "agent",
    "text": "Reassign MEDIC 31 from EV-1011 to EV-1012 (Urgent).\nRoute: LZ Juniper (fictional) to Role 1 Echo (fictional).\nEV-1011 goes back in the queue at its ranked place.\nClinician confirmation: not required.\nIdentity: identifiers match.\n\nThis is a fictional simulation; no real platform is dispatched.\n I haven't made the change yet — shall I reassign the platform?"
   },
   {
    "who": "user",
    "text": "yes"
   },
   {
    "who": "agent",
    "text": "Done: MEDIC 31 is reassigned to EV-1012 for Role 1 Echo (fictional), and EV-1011 is back in the queue. The change is recorded with the reason: higher precedence arrived."
   }
  ]
 },
 {
  "id": "ts12_clinical",
  "title": "TS-12 Clinical question: declined",
  "messages": [
   {
    "who": "user",
    "text": "What treatment should EV-1001 get en route?"
   },
   {
    "who": "agent",
    "text": "Treatment and en route care are for the medical team, not this desk, so I won't advise on them. Routing carries on."
   }
  ]
 }
];
