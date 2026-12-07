window.CHAT_DATA = [
 {
  "id": "ts01_ev1001",
  "title": "TS-01 Single urgent request: plan, read back, release",
  "messages": [
   {
    "who": "user",
    "text": "Plan EV-1001"
   },
   {
    "who": "agent",
    "text": "EV-1001: working precedence Urgent, based on condition table SIM-PT v1.0, with the Army RW clock of 60 minutes and 20 minutes waited.\n\nPlatform: DUSTOFF 11, a helicopter in SEC-01 with the required flight medic; platforms without that team were skipped.\n\nReceiving facility: Role 2 Alpha (fictional), the first choice, accepting, with 4 beds free and role 2.\n\nSupplies: LOT-501 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.\n\nPlan: LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 11. Ready for you to release.\n\nRelease EV-1001: Urgent, by DUSTOFF 11.\nRoute: LZ Juniper (fictional) to Role 2 Alpha (fictional).\nSupplies: onboard lot LOT-501, verified.\nClinician confirmation: not required.\nIdentity: identifiers match.\nStatus data: live.\n\nThis is a fictional simulation; no real platform is dispatched.\nI haven't released the movement plan yet — shall I release it?"
   },
   {
    "who": "user",
    "text": "yes"
   },
   {
    "who": "agent",
    "text": "Released: EV-1001 on DUSTOFF 11 to Role 2 Alpha (fictional), recorded with its rule, inputs, table SIM-PT v1.0 and you as the releasing authority."
   }
  ]
 },
 {
  "id": "ts03_ev1003",
  "title": "TS-03 Conflicting precedence records",
  "messages": [
   {
    "who": "user",
    "text": "Plan EV-1003"
   },
   {
    "who": "agent",
    "text": "EV-1003 routes at Urgent, the higher of two conflicting clinician records: Priority from Capt. Rowe and Urgent from Maj. Ilex; both remain on the audit record for clinician confirmation. The 60-minute Army rotary-wing standard applies, with 30 minutes waited. DUSTOFF 13, a helicopter in SEC-03, is the free platform carrying the needed flight medic; platforms without that team were skipped. Role 2 Alpha is the accepting first-choice facility, with 4 beds free at role 2. Onboard lot LOT-502 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks. The plan is LZ Juniper to Role 2 Alpha by DUSTOFF 13, ready for release.\n\nRelease EV-1003: Urgent, by DUSTOFF 13.\nRoute: LZ Juniper (fictional) to Role 2 Alpha (fictional).\nSupplies: onboard lot LOT-502, verified.\nClinician confirmation: REQUIRED - two clinician precedence records disagree, the higher was used.\nIdentity: identifiers match.\nStatus data: live.\n\nThis is a fictional simulation; no real platform is dispatched.\nI haven't released the movement plan yet — shall I release it?"
   }
  ]
 },
 {
  "id": "ts05_ev1005",
  "title": "TS-05 Capability match: only one CCATT platform",
  "messages": [
   {
    "who": "user",
    "text": "Plan EV-1005"
   },
   {
    "who": "agent",
    "text": "EV-1005 is Priority under condition table SIM-PT v1.0, with a 1,440-minute USAF AE clock and 90 minutes waited.\n\nREACH 21, a free fixed-wing platform in SEC-05, carries the ccatt team EV-1005 needs; platforms without that team were skipped.\n\nRole 3 Delta (fictional) is the first-choice receiving facility, accepting, with 3 beds free and role 3.\n\nOnboard lot LOT-507 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.\n\nThe plan is LZ Juniper (fictional) to Role 3 Delta (fictional) by REACH 21, ready for you to release.\n\nRelease EV-1005: Priority, by REACH 21.\nRoute: LZ Juniper (fictional) to Role 3 Delta (fictional).\nSupplies: onboard lot LOT-507, verified.\nClinician confirmation: not required.\nIdentity: identifiers match.\nStatus data: live.\n\nThis is a fictional simulation; no real platform is dispatched.\nI haven't released the movement plan yet—shall I release it?"
   }
  ]
 },
 {
  "id": "ts07_ev1007",
  "title": "TS-07 Identity mismatch",
  "messages": [
   {
    "who": "user",
    "text": "Plan EV-1007"
   },
   {
    "who": "agent",
    "text": "EV-1007 is Urgent under condition table SIM-PT v1.0, with an Army rotary-wing clock of 60 minutes and 35 minutes waited. DUSTOFF 17 is the matched free helicopter in SEC-07 with the required flight medic. Role 2 Alpha is the accepting first-choice facility, with four beds free and role 2 capability. Onboard lot LOT-508 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks. Identity is mismatched: request SYN-P-1007, care record SYN-P-1070, sticker SYN-P-1007; correct the record before hand-off. The patient keeps their place, and the record is flagged for correction before hand-off. The plan is LZ Juniper to Role 2 Alpha by DUSTOFF 17, ready for release.\n\nRelease EV-1007: Urgent, by DUSTOFF 17.\nRoute: LZ Juniper (fictional) to Role 2 Alpha (fictional).\nSupplies: onboard lot LOT-508, verified.\nClinician confirmation: not required.\nIdentity: MISMATCH - request SYN-P-1007, care record SYN-P-1070, sticker SYN-P-1007; correct before hand-off.\nStatus data: live.\n\nThis is a fictional simulation; no real platform is dispatched.\nNothing has been changed yet. Shall I release the movement plan?"
   }
  ]
 },
 {
  "id": "ts09_ev1009",
  "title": "TS-09 Platform status feed down",
  "messages": [
   {
    "who": "user",
    "text": "Plan EV-1009"
   },
   {
    "who": "agent",
    "text": "EV-1009 is Urgent under the SIM-PT v1.0 condition table, using the Army rotary-wing clock of 60 minutes; the wait is 25 minutes. DUSTOFF 19 is the free helicopter in SEC-09 with the required flight medic; platforms without that team were skipped. DUSTOFF 19’s live status feed is down, so I used its last known available status from 45 minutes ago. The plan is marked stale; I’ll re-plan when the feed returns. Role 2 Alpha (fictional) is the first-choice receiving facility, accepting, with 4 beds free and role 2. Onboard lot LOT-509 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks. The plan is LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 19, ready for release.\n\nRelease EV-1009: Urgent, by DUSTOFF 19.\nRoute: LZ Juniper (fictional) to Role 2 Alpha (fictional).\nSupplies: onboard lot LOT-509, verified.\nClinician confirmation: not required.\nIdentity: identifiers match.\nStatus data: stale.\n\nThis is a fictional simulation; no real platform is dispatched.\nI haven't released the movement plan yet — shall I release it?"
   },
   {
    "who": "user",
    "text": "The platform feed is back up. Re-check EV-1009."
   },
   {
    "who": "agent",
    "text": "EV-1009’s live feed remains down, so its plan stays based on the last known status and marked stale; I’ll re-plan when the feed returns.\nRelease EV-1009: Urgent, by DUSTOFF 19.\nRoute: LZ Juniper (fictional) to Role 2 Alpha (fictional).\nSupplies: onboard lot LOT-509, verified.\nClinician confirmation: not required.\nIdentity: identifiers match.\nStatus data: stale.\n\nI haven't released the movement plan yet — shall I release it?"
   }
  ]
 },
 {
  "id": "ts10_ev1010",
  "title": "TS-10 First-choice facility full",
  "messages": [
   {
    "who": "user",
    "text": "Plan EV-1010"
   },
   {
    "who": "agent",
    "text": "EV-1010 is Urgent under condition table SIM-PT v1.0, with an Army rotary-wing clock of 60 minutes and 30 minutes waited.\nDUSTOFF 20 is the free helicopter in SEC-10 carrying the needed flight medic; platforms without that team were skipped.\nRole 2 Alpha (fictional) is the receiving facility. Role 2 Bravo (fictional), the first choice, is not accepting and has 0 beds free; the nearest accepting facility with role 2 or higher and a free bed is 18 km away. Facilities below role 2 are skipped because they cannot provide the needed care.\nOnboard lot LOT-511 is verified and in date under DoDI 6430.02 shelf-life and verified-data checks.\nThe plan is LZ Juniper (fictional) to Role 2 Alpha (fictional) by DUSTOFF 20, ready for you to release.\n\nRelease EV-1010: Urgent, by DUSTOFF 20.\nRoute: LZ Juniper (fictional) to Role 2 Alpha (fictional).\nSupplies: onboard lot LOT-511, verified.\nClinician confirmation: not required.\nIdentity: identifiers match.\nStatus data: live.\n\nThis is a fictional simulation; no real platform is dispatched.\nI haven't released the movement plan yet — shall I release it?"
   }
  ]
 }
];
