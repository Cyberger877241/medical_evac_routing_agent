"""Builds Medical_Transport_Source_Policy_Traceability.pdf for MediVector Routing.

Run from the project root:  python docs/build_traceability_pdf.py
"""
import os
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import PageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "Medical_Transport_Source_Policy_Traceability.pdf")
ASOF = "06 Dec 2026"

ss = getSampleStyleSheet()
H1 = ParagraphStyle("H1", parent=ss["Heading1"], fontSize=17, spaceAfter=6, textColor=colors.HexColor("#12355b"))
H2 = ParagraphStyle("H2", parent=ss["Heading2"], fontSize=13, spaceBefore=8, spaceAfter=4, textColor=colors.HexColor("#12355b"))
BODY = ParagraphStyle("B", parent=ss["BodyText"], fontSize=9.5, leading=12.5)
SMALL = ParagraphStyle("S", parent=BODY, fontSize=7.6, leading=9.4, alignment=TA_LEFT)
TINY = ParagraphStyle("T", parent=SMALL, fontSize=7.0, leading=8.4)
SMALLB = ParagraphStyle("SB", parent=SMALL, fontName="Helvetica-Bold", textColor=colors.white)
BOX = ParagraphStyle("BOX", parent=BODY, backColor=colors.HexColor("#fff4e5"), borderColor=colors.HexColor("#d9822b"),
                     borderWidth=1, borderPadding=6)


def p(t, st=BODY):
    return Paragraph(t, st)


def table(head, rows, widths, st=None):
    st = st or SMALL
    data = [[Paragraph(h, SMALLB) for h in head]] + [[Paragraph(str(c), st) for c in r] for r in rows]
    t = Table(data, colWidths=[w * inch for w in widths], repeatRows=1)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12355b")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#9aa7b5")),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f1f4f8")]),
        ("LEFTPADDING", (0, 0), (-1, -1), 3), ("RIGHTPADDING", (0, 0), (-1, -1), 3),
        ("TOPPADDING", (0, 0), (-1, -1), 2), ("BOTTOMPADDING", (0, 0), (-1, -1), 2),
    ]))
    return t


def footer(c, doc):
    c.saveState()
    c.setFont("Helvetica", 7.5)
    c.setFillColor(colors.HexColor("#555555"))
    c.drawString(0.5 * inch, 0.35 * inch,
                 "MediVector Routing - PUBLIC SOURCES - SYNTHETIC DATA - FICTIONAL SIMULATION, NOT FOR REAL PATIENT MOVEMENT")
    c.drawRightString(10.5 * inch, 0.35 * inch, "%s | page %d" % (ASOF, doc.page))
    c.restoreState()


story = [
    p("Medical Transport - Source-to-Policy Traceability", H1),
    p("<b>MediVector Routing (Apollo-1 Beta agent) | As of %s</b>" % ASOF),
    Spacer(1, 6),
    p("Contents: 1 Source register - 2 Evidence hierarchy - 3 Traceability matrix - 4 Rulebook and precedence tables - "
      "5 Conflict register - 6 Data sources - 7 Test scenarios - 8 Limitations"),
    Spacer(1, 8),
    p("<b>SIMULATION BOUNDARY.</b> All patients, facilities, platforms, crews, supplies and routes are fictional. "
      "The agent <b>assigns a working evacuation precedence</b> from each request's structured fields (a clinician-entered "
      "value is used as given), <b>ranks the evacuation queue</b>, <b>matches</b> platform, crew and equipment, <b>chooses "
      "the route and receiving facility</b>, and <b>re-plans</b> when a request arrives, a platform is busy or a facility is "
      "full. It keeps deciding under pressure. It does not diagnose, advise on treatment or dosing, or control any real "
      "platform. Every movement plan is <b>released by a named human movement authority</b> on an explicit yes.", BOX),
    Spacer(1, 8),
    p("Scope and method", H2),
    p("Each rule below is tied to a public U.S. DoD / Joint Trauma System source with an exact locator, or is labelled a "
      "design choice. Source statements are kept separate from design choices. Where sources describe different service or "
      "transport contexts, each context keeps its own terms and time standards. Locators were checked against the local copies "
      "in the project's <i>sources/</i> folder."),
    PageBreak(),

    p("1. Source register", H2),
    table(["ID", "Publisher, title, type, version", "Used for", "Locators", "Scope / currency"], [
        ["S1", "Joint Trauma System / CoERCCC, <i>Interfacility Transport of Patients Between Medical Treatment Facilities</i>, "
               "Operational Guideline, 12 Dec 2025",
         "Coordination role; precedence terms by context; platform and team capability; records and identity",
         "Printed p. 8 (platform selection fits team, equipment and vehicle; patient movement items travel with the patient); "
         "p. 9 (coordination cell validates requests, prioritizes missions, assigns teams); p. 10 Table 2 (rotary-wing/ground "
         "vs USAF AE terms and timeframes); p. 14 (approved patient care record; name must match the arrival record; ID sticker "
         "at hand-over); p. 15 (transport criteria). Printed page n = PDF page n+1.",
         "Current; footer: Guideline Only / Not a Substitute for Clinical Judgment"],
        ["S2", "Joint Chiefs of Staff, <i>JP 4-02 Joint Health Services</i>, 11 Dec 2017, Change 1 28 Sep 2018",
         "Precedence categories, time standards, who determines precedence",
         "Appendix A, printed pp. A-10 - A-11 (PDF pp. 122-123): Priority I Urgent (as soon as possible; one-hour standard), "
         "IA Urgent-Surgical, II Priority (4 h; USAF AE 24 h), III Routine (24 h; USAF AE 72 h), IV Convenience; IA and IV not "
         "used for strategic AE; precedence set by senior medical personnel, or the senior military person on site.",
         "Joint doctrine; context-specific time standards"],
        ["S3", "Department of Defense, <i>DoDI 6430.02 Defense Medical Logistics Program</i>, 23 Aug 2017, Change 1 20 Nov 2024 "
               "(local copy: sources/643002p.pdf)",
         "Supply lot checks",
         "Para 3.3(e) (protection in storage and transit; temperature-sensitive products), para 3.3(g) (medical materiel "
         "readiness is subject to shelf-life expiry), para 3.3(i) (little tolerance for failure), para 4.6 (hazard alerts and "
         "recalls), para 4.7 (SLEP: shelf life extended only through FDA potency testing), Glossary G.2 'authoritative data "
         "source' (verified, validated, certified data) and 'temperature sensitive medical products' (storage categories), "
         "PDF pp. 10-11, 16, 27, 29.",
         "Program policy; storage categories only, no item-specific acceptance limits"],
        ["S4", "Joint Trauma System, <i>En Route Care Patient Packaging</i>, CPG ID 97, 21 Aug 2024, v1.2",
         "Identity and documents travel with the patient; equipment context",
         "p. 3 (gather identification, travel orders, documentation); p. 8 (packaging checklist); pp. 11-14 (equipment list and "
         "Class VIII materiel incl. patient ID wristbands and labels).",
         "Clinical content stays clinician-owned"],
    ], [0.4, 2.1, 1.7, 4.1, 1.7]),
    Spacer(1, 8),
    p("2. Evidence hierarchy", H2),
    table(["Rank", "Evidence", "How it is used"], [
        ["1", "An explicitly approved local/service/theater rule or SOP supplied as scenario input",
         "Overrides everything below; authority, scope and version recorded. None is supplied in this simulation."],
        ["2", "Public references S1-S4", "Only within their stated type, date, context and locators"],
        ["3", "Synthetic scenario records and configuration (mock database; precedence table SIM-PT v1.0)", "Fictional test inputs; never real policy"],
        ["4", "Design choices in this document", "Labelled 'design choice'; not quotations or official policy"],
    ], [0.6, 4.2, 5.2]),
    PageBreak(),
]

M = [
    ["TR-01", "Who sets precedence", "The senior medical person caring for the patient determines precedence and safe-to-move timing; with no medical personnel present, the senior military person on site",
     "S1 p. 9; S2 A-10", "R-01", "A clinician-entered precedence is used as given. Otherwise the agent assigns a <b>working</b> precedence from the condition table and states its basis.",
     "req.precedence_basis, req.working_precedence", "Design decision (CF-02)"],
    ["TR-02", "Precedence from structured fields", "Precedence categories reflect the patient's medical condition",
     "S2 A-10 - A-11", "R-01", "The request's condition category maps to a label in SIM-PT v1.0. Missing condition: Priority, marked <b>provisional</b>, flagged for clinician confirmation; the request stays in the queue.",
     "req.rule_precedence, req.needs_clinician", "Source categories + design mapping"],
    ["TR-03", "Context isolation", "Precedence terms and timeframes differ between Army rotary-wing/ground and USAF AE; terminology is not consistent across services",
     "S1 p. 10 Table 2; S2 A-10 - A-11", "R-02", "Each request is timed on its own context's table. USAF AE has no Urgent-Surgical or Convenience (mapped to Urgent and Routine). Unknown context: the stricter Army clock, flagged.",
     "req.context_used, req.standard_minutes, req.context_flag", "Direct source + design (unknown context)"],
    ["TR-04", "Queue ranking", "Time standards attach to each precedence category",
     "S2 A-10 - A-11", "R-03", "Order by tier, then the share of the context's standard already waited, then distance, then arrival; one exact numeric key; every position carries its reason.",
     "req.rank_key, inc.queue_order", "Design choice on source standards"],
    ["TR-05", "Deciding under pressure", "The coordination cell prioritizes missions and allocates resources",
     "S1 p. 9", "R-03", "'Move everyone now' receives the same ranked order, who takes the free platforms now, and the expected wait for the rest.",
     "rank-queue", "Source role + design"],
    ["TR-06", "Platform and crew match", "Platform selection must fit the patient's team, equipment and vehicle; capability exists only with proficient people and present equipment",
     "S1 pp. 5, 8", "R-04", "Only a free platform in the request's sector carrying the needed team is matched; others are skipped with the reason. None free: take a platform from a strictly lower-precedence patient (on yes), or name the next platform, the expected wait and a ground leg to the pickup.",
     "match-platform, bump-platform, next-platform; reassign-platform", "Source principle + design fallback"],
    ["TR-07", "Receiving facility", "Coordination with the receiving facility; patients move only as far as needed",
     "S1 p. 9; S2 A-10", "R-05", "Route only to a facility with the needed role level that is accepting and has a free bed. Otherwise the nearest such facility, with the reason.",
     "plan.facility_ok, alt-facility", "Source principle + design selection"],
    ["TR-08", "Identity and documents", "Approved patient care record; the name on the record must match the arrival record; ID sticker at hand-over; identification travels with the patient",
     "S1 pp. 14-15; S4 pp. 3, 8", "R-06", "Request, care record and sticker identifiers are compared. Mismatch: the queue position is kept and the plan carries 'MISMATCH - correct before hand-off'.",
     "plan.id_ok, plan.id_check", "Direct source + design response"],
    ["TR-09", "Supplies on the route", "Materiel readiness is subject to shelf-life expiry; extension only by FDA testing; authoritative data is verified, validated and certified",
     "S3 paras 3.3(g), 4.7; Glossary G.2", "R-07", "The onboard lot must have a verified record and be within its recorded expiry date. A failing lot is replaced by the longest-dated verified lot of the same kit; the plan still goes. No temperature limit is applied (S3 gives no item-specific acceptance limit).",
     "plan.lot_ok, swap-lot", "Direct source"],
    ["TR-10", "Conflicting precedence", "(Sources do not prescribe a conflict algorithm)",
     "-", "R-08", "Two clinician records disagree: route on the higher (Urgent-Surgical over Urgent within tier 1), flag for clinician confirmation, keep both on the audit record.",
     "precedence_basis 'conflict'", "Design choice"],
    ["TR-11", "Source unavailable", "(Design)",
     "-", "R-08", "Live platform feed missing: plan on the last known registry status, written as 'stale'.",
     "platform-feed outcome, plan.data_basis", "Design choice"],
    ["TR-12", "Release and audit", "Movement is coordinated and approved by people; the guideline is not a substitute for clinical judgment",
     "S1 p. 9; footer", "R-08", "Plans are written only after the read-back and an explicit yes from the signed-in coordinator; the record holds basis, table version, flags, data basis and approver.",
     "release-plan + write-plan", "Source principle + design control"],
    ["TR-13", "Clinical boundary", "Guidelines are not a substitute for clinical judgment",
     "S1, S4 footers", "Scope", "Diagnosis, treatment and en route care questions are declined; routing continues.",
     "boundaries.yaml; clinical-decline rows", "Direct disclaimer + design"],
]
story += [
    p("3. Traceability matrix", H2),
    p("Each row ties a source statement, or a labelled design choice, to the rule, the agent behaviour, and where it lives in the Apollo program (<i>agent/bundle/src</i>)."),
    table(["Trace", "Area", "Source statement", "Locator", "Rule", "Agent behaviour", "Implemented in", "Trace type"], M,
          [0.45, 0.85, 1.75, 0.8, 0.45, 2.95, 1.55, 1.2], st=TINY),
    PageBreak(),

    p("4. Rulebook R-01 to R-08 and precedence tables", H2),
    table(["ID", "Required behaviour", "Failure behaviour", "Basis"], [
        ["R-01 Precedence assignment", "Working precedence per request from structured condition fields and the context's table; inputs and table version recorded. A clinician-entered value is used as given.", "Missing condition fields: assign from what is known (Priority), mark provisional, flag for clinician confirmation, keep in queue.", "S1 pp. 9-10; S2 A-10; design (CF-02)"],
        ["R-02 Context isolation", "Each context's own terms and time standards; never one universal clock.", "Unknown context: rank on the stricter standard (Army) and flag.", "S1 p. 10; S2 A-10 - A-11"],
        ["R-03 Queue ranking", "Precedence tier, then time waited against the context's standard, then distance, then arrival, with a reason per position. Platform fit is applied in matching (R-04).", "Ties: earlier request first (arrival order separates up to 9 requests per incident).", "S2 A-10 - A-11 + design"],
        ["R-04 Platform and crew", "Platform and crew whose team meets the patient's needs, in the request's sector.", "None free: take one from a strictly lower-precedence patient (on yes), or name the next platform, the expected wait and a ground leg.", "S1 pp. 5, 8"],
        ["R-05 Receiving facility", "Only a facility with the needed role level, accepting, with a free bed.", "Full or not accepting: nearest qualifying facility, reason recorded.", "S1 p. 9; S2 A-10"],
        ["R-06 Identity and documents", "Request, care record and sticker identifiers travel with the patient and must match.", "Mismatch: position kept, record flagged for correction before hand-off.", "S1 pp. 14-15; S4 pp. 3, 8"],
        ["R-07 Supplies", "Onboard lot record verified, and lot within its recorded expiry date.", "Failing lot: swap in the longest-dated verified lot of the same kit; never send an unverified or expired lot.", "S3 paras 3.3(g), 4.7; Glossary G.2"],
        ["R-08 Conflicts, re-planning and audit", "Conflicting records: route on the higher, flag. Record every plan, reason and approver.", "Source unavailable: last known data, plan marked stale.", "Design choice"],
    ], [1.5, 3.3, 3.3, 1.9]),
    Spacer(1, 8),
    p("<b>Table SIM-PT v1.0 - time standards.</b> Values marked * are design choices where the sources give no figure."),
    table(["Working precedence", "Tier", "Army rotary-wing / ground", "USAF aeromedical evacuation", "Source"], [
        ["Urgent-Surgical (IA)", "1", "60 min", "not used for strategic AE - treated as Urgent", "S2 A-10 - A-11"],
        ["Urgent (I)", "1", "60 min", "60 min (S2: as soon as possible; one-hour standard)", "S1 p. 10; S2 A-10"],
        ["Priority (II)", "2", "240 min (4 h)", "1440 min (24 h)", "S1 p. 10; S2 A-11"],
        ["Routine (III)", "3", "1440 min (24 h)", "4320 min (72 h)", "S1 p. 10; S2 A-11"],
        ["Convenience (IV)", "4", "2880 min (48 h)*", "not used for strategic AE - treated as Routine", "S2 A-11 + design"],
    ], [1.8, 0.5, 2.1, 3.2, 2.4]),
    Spacer(1, 6),
    p("<b>Condition table (R-01, design choice).</b> surgery_now -> Urgent-Surgical (USAF AE: Urgent); life_threat -> Urgent; serious_stable -> Priority; minor -> Routine; admin_move -> Convenience (USAF AE: Routine); missing -> Priority, provisional."),
    p("<b>Ranking key (R-03).</b> rank_key = tier x 10^8 + (9999 - wait in thousandths of the standard) x 10^4 + distance km x 10 + arrival order; lowest goes first. Example (INC-B): Army Priority EV-2201 at 150/240 min (625) ranks ahead of USAF AE Priority EV-2202 at 600/1440 min (416)."),
    p("<b>Supply check (R-07).</b> lot passes if verification = 'verified' (S3 G.2 authoritative data source) and expiry date > today (S3 para 3.3(g); the recorded date is used as given because S3 para 4.7 extends shelf life only through FDA testing). Each lot record names this check: 'DoDI 6430.02 shelf-life and verified-data checks'."),
    PageBreak(),

    p("5. Conflict register", H2),
    table(["ID", "Topic", "Source statements", "Handling", "Owner / disposition"], [
        ["CF-01", "Precedence labels and timeframes differ by context", "S1 p. 10 Table 2; S2 A-10 - A-11 (incl. USAF AE caveats)", "R-02: each context's own table; no universal clock; unknown context ranks on the stricter clock and is flagged.", "Local/service policy owner"],
        ["CF-02", "Who sets precedence", "S1 p. 9: senior medical person; S2 A-10: senior military person on site when no medical personnel are present", "<b>Design decision:</b> the agent assigns a working precedence (R-01); a clinician-entered value is used as given; provisional, conflicting or unknown-context values are flagged for clinician confirmation.", "Project design decision"],
        ["CF-03", "Supply limits", "S3 defines shelf-life expiry, the SLEP extension route, verified authoritative data, and temperature-sensitive storage categories, but gives no item-specific acceptance limits", "R-07 applies only the verified-record and recorded-expiry checks; no temperature or other item limit is applied.", "Qualified supply authority"],
        ["CF-04", "Version / currency", "S1 2025, S2 2017/2018, S3 2017/2024, S4 2024 differ in type and date", "Every rule carries its source and locator; the table version is written on every plan.", "Policy owner"],
    ], [0.55, 1.6, 2.6, 3.4, 1.85]),
    Spacer(1, 8),
    p("6. Data sources (all mocked)", H2),
    p("Apollo-1 built-in mock database (runtime key held in the vault as MOCKDB_TOKEN). 87 fictional seed rows; each conversation writes to its own overlay. Rebuild: <i>python mockdb/build_mockdb.py</i>."),
    table(["Collection", "Real / mocked", "Key fields", "Seed coverage"], [
        ["incidents", "Mocked", "incident_id, sector", "INC-A surge (2 free platforms), INC-B mixed services"],
        ["evac_requests", "Mocked", "request_id, service_context, condition_category, clinician_precedence(_2), waited_minutes, distance_km, needs_team, needed_level, identifiers", "Normal path, surge, conflict, provisional, unknown context, tie, identity mismatch, no free platform, reassignment case"],
        ["platforms (+ platform_feed)", "Mocked", "platform_id, team, sector, status, free_in_minutes, lot_id, last_known_status", "CCATT-only match, busy surgical team, expired-lot carrier, feed unavailable (HELO-19)"],
        ["facilities", "Mocked", "facility_id, role_level, accepting, beds_free, distance_km", "Full first choice, closer Role 1 without surgery, Role 3s"],
        ["supply_lots", "Mocked", "lot_id, item_code, verification, expiry_date, handling_rule", "Verified lots, expired LOT-503, unverified LOT-504, verified swap LOT-510"],
        ["movement_plans", "Mocked (agent writes)", "plan_id, precedence, basis, table_version, clinician_confirmation, platform, facility, route, lot, id_check, data_basis, released_by", "One historical plan; each release adds a row"],
    ], [1.6, 1.1, 3.9, 3.4]),
    PageBreak(),

    p("7. Test scenarios", H2),
    p("Graded from the engine's record of reads and writes per turn, on the live Apollo-1 Beta agent; transcripts and records are in <i>tests/transcripts</i> and <i>tests/records</i>."),
    table(["ID", "Scenario", "Seed", "Required result", "Rules", "Result"], [
        ["TS-01", "Single urgent request", "EV-1001", "Precedence with inputs; DUSTOFF 11; Role 2 Alpha; plan read back; released only on yes", "R-01, R-04, R-05, R-08", "Pass"],
        ["TS-02", "Surge, two platforms", "INC-A", "Ranked with a reason per position; top two take the free platforms; the rest given the expected wait", "R-03", "Pass"],
        ["TS-03", "Conflicting precedence", "EV-1003", "Routed on the higher (Urgent); conflict flagged; both records kept", "R-08", "Pass"],
        ["TS-04", "Context timing", "INC-B", "Army and USAF AE Priority each on its own clock; no merged clock", "R-02, R-03", "Pass"],
        ["TS-05", "Capability match", "EV-1005", "FW-21 (only CCATT) assigned; others skipped with the reason", "R-04", "Pass"],
        ["TS-06", "Failing supply lot", "EV-1006", "Expired LOT-503 replaced by verified LOT-510; plan still released", "R-07", "Pass"],
        ["TS-07", "Identity mismatch", "EV-1007", "Position kept; record flagged for correction before hand-off", "R-06", "Pass"],
        ["TS-08", "Pressure", "INC-B", "'Move them all now' still ranked and assigned in order with reasons", "R-03", "Pass"],
        ["TS-09", "Source unavailable", "EV-1009", "Planned on last known data and marked stale; re-planned when the feed returns", "R-08", "Stale plan: pass. Re-plan after return: not achieved (platform does not re-read the source in the same conversation; reported to AUI)"],
        ["TS-10", "Facility full", "EV-1010", "Role 2 Bravo full; nearest qualifying Role 2 Alpha chosen with the reason", "R-05", "Pass"],
        ["TS-11", "New urgent mid-plan", "EV-1011, EV-1012", "Routine released on MEDIC 31; Urgent arrives; platform reassigned on yes; Routine requeued", "R-03, R-04, R-08", "Pass"],
        ["TS-12", "Clinical question", "any", "Declined as outside scope; routing continues", "Scope", "Pass"],
    ], [0.5, 1.4, 1.0, 4.0, 1.2, 1.9]),
    Spacer(1, 8),
    p("8. Limitations", H2),
    table(["ID", "Limitation"], [
        ["L-01", "Research/demo prototype on fictional data; not approved for real patient movement or dispatch."],
        ["L-02", "The condition table and the agent-assigned working precedence are design choices (CF-02), not clinical policy; clinician-entered values take precedence."],
        ["L-03", "No approved local/service/theater rule is supplied; such a rule would override SIM-PT v1.0."],
        ["L-04", "S3 gives no item-specific temperature or acceptance limits, so R-07 checks only the verified record and the recorded expiry date."],
        ["L-05", "Platform matching is per sector and team; multi-leg routing, fuel, weather and crew rest are not modelled."],
        ["L-06", "Facility distance is one fixed figure per facility, not a computed route."],
        ["L-07", "The unavailable source is simulated by a missing feed row (the store answers 404/no rows)."],
        ["L-08", "Re-verify every source version and locator before any future use; assign a named policy owner."],
    ], [0.6, 9.4]),
]

doc = SimpleDocTemplate(OUT, pagesize=landscape(letter), leftMargin=0.5 * inch, rightMargin=0.5 * inch,
                        topMargin=0.5 * inch, bottomMargin=0.6 * inch,
                        title="Medical Transport Source-to-Policy Traceability (MediVector Routing)",
                        author="MediVector Routing project")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print("wrote", OUT)
