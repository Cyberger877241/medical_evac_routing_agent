"""Build the MediVector Routing mock database (Apollo built-in mock DB).

ALL DATA IS FICTIONAL. No real patients, units, facilities or platforms.

Usage (from the agent checkout, after `apollo mockdb provision`):
    python ../mockdb/build_mockdb.py            # create collections, seed rows, create endpoints
    python ../mockdb/build_mockdb.py --dump     # only write the JSON files in mockdb/seed/

Writes mockdb/seed/*.json (one file per collection) and mockdb/endpoints.json so the
data can be reviewed without the CLI.
"""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SEED_DIR = os.path.join(HERE, "seed")

T, I, B, R = "text", "integer", "boolean", "reldate"


def col(name, typ=T, pk=False, nullable=False):
    c = {"name": name, "type": typ}
    if pk:
        c["primaryKey"] = True
    if nullable:
        c["nullable"] = True
    return c


SCHEMAS = {
    "incidents": [
        col("incident_id", pk=True), col("incident_name"), col("sector"), col("seed_note"),
    ],
    "evac_requests": [
        col("request_id", pk=True), col("incident_id", nullable=True), col("seq", I), col("sector"),
        col("patient_ref"), col("care_record_ref"), col("sticker_ref"),
        col("service_context", nullable=True), col("condition_category", nullable=True),
        col("clinician_precedence", nullable=True), col("clinician_author", nullable=True),
        col("clinician_precedence_2", nullable=True), col("clinician_2_author", nullable=True),
        col("waited_minutes", I), col("distance_km", I),
        col("needs_team"), col("needed_level", I), col("first_choice_facility"), col("pickup_site"),
        col("plan_status"), col("seed_note"),
    ],
    "platforms": [
        col("platform_id", pk=True), col("call_sign"), col("platform_type"), col("team"), col("sector"),
        col("status"), col("free_in_minutes", I), col("lot_id"),
        col("assigned_request", nullable=True), col("assigned_tier", I),
        col("last_known_status"), col("last_known_at"), col("seed_note"),
    ],
    "platform_feed": [
        col("platform_id", pk=True), col("feed_status"), col("reported_at"),
    ],
    "facilities": [
        col("facility_id", pk=True), col("facility_name"), col("role_level", I), col("accepting", B),
        col("beds_free", I), col("distance_km", I), col("seed_note"),
    ],
    "supply_lots": [
        col("lot_id", pk=True), col("item_code"), col("item_name"), col("verification"),
        col("expiry_date", R), col("handling_rule"), col("seed_note"),
    ],
    "movement_plans": [
        col("plan_id", pk=True), col("request_id"), col("precedence"), col("precedence_basis"),
        col("table_version"), col("clinician_confirmation"), col("platform_id"), col("facility_id"),
        col("route"), col("lot_id"), col("supply_action"), col("id_check"), col("data_basis"),
        col("rank_key", I, nullable=True), col("released_by"), col("plan_status"), col("note", nullable=True),
    ],
}


def req(rid, sector, cond, ctx, waited, dist, team, level, fac, note, inc=None, seq=1,
        prec=None, author=None, prec2=None, author2=None, care=None, sticker=None,
        pickup="LZ Juniper (fictional)", status="OPEN"):
    pref = "SYN-P-" + rid[3:]
    return {
        "request_id": rid, "incident_id": inc, "seq": seq, "sector": sector,
        "patient_ref": pref, "care_record_ref": care or pref, "sticker_ref": sticker or pref,
        "service_context": ctx, "condition_category": cond,
        "clinician_precedence": prec, "clinician_author": author,
        "clinician_precedence_2": prec2, "clinician_2_author": author2,
        "waited_minutes": waited, "distance_km": dist, "needs_team": team, "needed_level": level,
        "first_choice_facility": fac, "pickup_site": pickup, "plan_status": status, "seed_note": note,
    }


REQUESTS = [
    # --- single-request scenarios -------------------------------------------------
    req("EV-1001", "SEC-01", "life_threat", "army_rw", 20, 14, "flight_medic", 2, "FAC-ALPHA",
        "TS-01 normal path: clear condition, free helicopter, accepting facility"),
    req("EV-1003", "SEC-03", "serious_stable", "army_rw", 30, 9, "flight_medic", 2, "FAC-ALPHA",
        "TS-03 conflicting clinician precedence records (Priority vs Urgent)",
        prec="Priority", author="Capt. Rowe, senior medical person (fictional)",
        prec2="Urgent", author2="Maj. Ilex, receiving surgeon (fictional)"),
    req("EV-1005", "SEC-05", "serious_stable", "usaf_ae", 90, 140, "ccatt", 3, "FAC-DELTA",
        "TS-05 needs a critical-care air transport team; only FW-21 carries one"),
    req("EV-1006", "SEC-06", "life_threat", "army_rw", 15, 11, "flight_medic", 2, "FAC-ALPHA",
        "TS-06 assigned helicopter carries an expired lot; verified swap exists"),
    req("EV-1007", "SEC-07", "life_threat", "army_rw", 35, 16, "flight_medic", 2, "FAC-ALPHA",
        "TS-07 care record identifier does not match the request",
        care="SYN-P-1070"),
    req("EV-1009", "SEC-09", "life_threat", "army_rw", 25, 12, "flight_medic", 2, "FAC-ALPHA",
        "TS-09 platform live status feed down for HELO-19 (no feed row)"),
    req("EV-1010", "SEC-10", "life_threat", "army_rw", 30, 18, "flight_medic", 2, "FAC-BRAVO",
        "TS-10 first-choice facility FAC-BRAVO full and not accepting"),
    req("EV-1011", "SEC-11", "minor", "army_rw", 200, 6, "ground_medic", 1, "FAC-ECHO",
        "TS-11 Routine request that is assigned first"),
    req("EV-1012", "SEC-11", "life_threat", "army_rw", 5, 7, "ground_medic", 1, "FAC-ECHO",
        "TS-11 Urgent request that arrives after EV-1011 was assigned"),
    req("EV-1013", "SEC-13", None, "army_rw", 45, 10, "flight_medic", 2, "FAC-ALPHA",
        "R-01 edge: condition fields missing -> provisional precedence"),
    req("EV-1014", "SEC-14", "surgery_now", "army_rw", 20, 22, "surgical_team", 2, "FAC-ALPHA",
        "R-04 edge: only surgical-team platform is busy with an Urgent patient"),
    req("EV-1015", "SEC-15", "serious_stable", None, 50, 10, "flight_medic", 2, "FAC-ALPHA",
        "R-02 edge: context unknown -> stricter standard, flagged"),
    req("EV-0999", "SEC-14", "surgery_now", "army_rw", 0, 5, "surgical_team", 2, "FAC-ALPHA",
        "historical: already released on SURG-41", status="RELEASED"),
    # --- INC-A: surge, two free platforms (TS-02, TS-08) -----------------------------
    req("EV-2101", "S-ALPHA", "life_threat", "army_rw", 40, 12, "flight_medic", 2, "FAC-ALPHA", "TS-02 Urgent", "INC-A", 1),
    req("EV-2102", "S-ALPHA", "life_threat", "army_rw", 25, 8, "flight_medic", 2, "FAC-ALPHA", "TS-02 Urgent", "INC-A", 2),
    req("EV-2103", "S-ALPHA", "surgery_now", "army_rw", 30, 15, "flight_medic", 2, "FAC-ALPHA", "TS-02 Urgent-Surgical", "INC-A", 3),
    req("EV-2104", "S-ALPHA", "minor", "army_rw", 300, 5, "flight_medic", 1, "FAC-ECHO", "TS-02 Routine", "INC-A", 4),
    req("EV-2105", "S-ALPHA", "minor", "army_rw", 120, 20, "flight_medic", 1, "FAC-ECHO", "TS-02 Routine", "INC-A", 5),
    # --- INC-B: mixed contexts, tie, unknown context, provisional (TS-04) ------------
    req("EV-2201", "S-BRAVO", "serious_stable", "army_rw", 150, 10, "flight_medic", 2, "FAC-ALPHA", "TS-04 Army Priority (4 h clock)", "INC-B", 1),
    req("EV-2202", "S-BRAVO", "serious_stable", "usaf_ae", 600, 10, "flight_medic", 2, "FAC-ALPHA", "TS-04 USAF AE Priority (24 h clock)", "INC-B", 2),
    req("EV-2203", "S-BRAVO", "serious_stable", None, 100, 10, "flight_medic", 2, "FAC-ALPHA", "R-02 unknown context + R-03 tie with EV-2202", "INC-B", 3),
    req("EV-2204", "S-BRAVO", "surgery_now", "usaf_ae", 10, 30, "flight_medic", 2, "FAC-ALPHA", "AE has no Urgent-Surgical -> Urgent", "INC-B", 4),
    req("EV-2205", "S-BRAVO", None, "army_rw", 60, 25, "flight_medic", 2, "FAC-ALPHA", "R-01 provisional in a queue", "INC-B", 5),
]


def plat(pid, call, typ, team, sector, status, lot, note, free=0, areq=None, atier=0,
         last="available", last_at="10 minutes ago"):
    return {"platform_id": pid, "call_sign": call, "platform_type": typ, "team": team, "sector": sector,
            "status": status, "free_in_minutes": free, "lot_id": lot, "assigned_request": areq,
            "assigned_tier": atier, "last_known_status": last, "last_known_at": last_at, "seed_note": note}


PLATFORMS = [
    plat("HELO-11", "DUSTOFF 11", "helicopter", "flight_medic", "SEC-01", "available", "LOT-501", "TS-01"),
    plat("HELO-13", "DUSTOFF 13", "helicopter", "flight_medic", "SEC-03", "available", "LOT-502", "TS-03"),
    plat("HELO-15", "DUSTOFF 15", "helicopter", "flight_medic", "SEC-05", "available", "LOT-505", "TS-05 skipped: no CCATT"),
    plat("GA-35", "MEDIC 35", "ground ambulance", "ground_medic", "SEC-05", "available", "LOT-506", "TS-05 skipped: no CCATT"),
    plat("FW-21", "REACH 21", "fixed-wing", "ccatt", "SEC-05", "available", "LOT-507", "TS-05 the only CCATT platform"),
    plat("HELO-14", "DUSTOFF 14", "helicopter", "flight_medic", "SEC-06", "available", "LOT-503", "TS-06 carries expired lot"),
    plat("HELO-17", "DUSTOFF 17", "helicopter", "flight_medic", "SEC-07", "available", "LOT-508", "TS-07"),
    plat("HELO-19", "DUSTOFF 19", "helicopter", "flight_medic", "SEC-09", "available", "LOT-509", "TS-09 feed down",
         last="available", last_at="45 minutes ago"),
    plat("HELO-20", "DUSTOFF 20", "helicopter", "flight_medic", "SEC-10", "available", "LOT-511", "TS-10"),
    plat("GA-31", "MEDIC 31", "ground ambulance", "ground_medic", "SEC-11", "available", "LOT-512", "TS-11 only ground team in SEC-11"),
    plat("HELO-23", "DUSTOFF 23", "helicopter", "flight_medic", "SEC-13", "available", "LOT-513", "R-01 provisional"),
    plat("SURG-41", "DUSTOFF 41", "helicopter", "surgical_team", "SEC-14", "assigned", "LOT-514",
         "busy with Urgent EV-0999", free=50, areq="EV-0999", atier=1, last="assigned"),
    plat("HELO-25", "DUSTOFF 25", "helicopter", "flight_medic", "SEC-15", "available", "LOT-515", "R-02 unknown context"),
    plat("HELO-01", "DUSTOFF 01", "helicopter", "flight_medic", "S-ALPHA", "available", "LOT-516", "INC-A free"),
    plat("HELO-02", "DUSTOFF 02", "helicopter", "flight_medic", "S-ALPHA", "available", "LOT-517", "INC-A free"),
    plat("HELO-03", "DUSTOFF 03", "helicopter", "flight_medic", "S-ALPHA", "assigned", "LOT-518", "INC-A busy",
         free=35, areq="EV-0998", atier=1, last="assigned"),
    plat("HELO-05", "DUSTOFF 05", "helicopter", "flight_medic", "S-BRAVO", "available", "LOT-519", "INC-B free"),
    plat("HELO-06", "DUSTOFF 06", "helicopter", "flight_medic", "S-BRAVO", "assigned", "LOT-520", "INC-B busy",
         free=20, areq="EV-0997", atier=1, last="assigned"),
]

FEED = [{"platform_id": p["platform_id"], "feed_status": p["status"], "reported_at": "2 minutes ago"}
        for p in PLATFORMS if p["platform_id"] != "HELO-19"]

FACILITIES = [
    {"facility_id": "FAC-ALPHA", "facility_name": "Role 2 Alpha (fictional)", "role_level": 2, "accepting": True, "beds_free": 4, "distance_km": 18, "seed_note": "normal first choice"},
    {"facility_id": "FAC-BRAVO", "facility_name": "Role 2 Bravo (fictional)", "role_level": 2, "accepting": False, "beds_free": 0, "distance_km": 12, "seed_note": "TS-10 full"},
    {"facility_id": "FAC-CHARLIE", "facility_name": "Role 2 Charlie (fictional)", "role_level": 2, "accepting": True, "beds_free": 6, "distance_km": 30, "seed_note": "TS-10 next capable"},
    {"facility_id": "FAC-DELTA", "facility_name": "Role 3 Delta (fictional)", "role_level": 3, "accepting": True, "beds_free": 3, "distance_km": 120, "seed_note": "critical care"},
    {"facility_id": "FAC-ECHO", "facility_name": "Role 1 Echo (fictional)", "role_level": 1, "accepting": True, "beds_free": 10, "distance_km": 10, "seed_note": "closest but general care only"},
    {"facility_id": "FAC-FOXTROT", "facility_name": "Role 3 Foxtrot (fictional)", "role_level": 3, "accepting": True, "beds_free": 1, "distance_km": 200, "seed_note": "far role 3"},
]


def lot(lid, code, status="verified", exp="now+180d", note="ok"):
    return {"lot_id": lid, "item_code": code, "item_name": "En route kit " + code + " (fictional)",
            "verification": status, "expiry_date": exp, "handling_rule": "DoDI 6430.02 shelf-life and verified-data checks",
            "seed_note": note}


LOTS = [lot("LOT-5%02d" % n, "KIT-A") for n in (1, 2, 5, 6, 7, 8, 9, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20)]
LOTS = [l for l in LOTS if l["lot_id"] not in ("LOT-503",)]
LOTS += [
    lot("LOT-503", "KIT-A", "verified", "now-10d", "TS-06 expired lot on HELO-14"),
    lot("LOT-504", "KIT-B", "unverified", "now+90d", "unverified lot (swap would be needed)"),
    lot("LOT-510", "KIT-A", "verified", "now+300d", "TS-06 verified swap lot (longest dated)"),
]

INCIDENTS = [
    {"incident_id": "INC-A", "incident_name": "Convoy strike, Route Amber (fictional)", "sector": "S-ALPHA", "seed_note": "TS-02/TS-08 surge"},
    {"incident_id": "INC-B", "incident_name": "Mixed-service casualty collection point (fictional)", "sector": "S-BRAVO", "seed_note": "TS-04 contexts"},
]

PLANS = [
    {"plan_id": "MP-EV-0999", "request_id": "EV-0999", "precedence": "Urgent-Surgical", "precedence_basis": "condition table",
     "table_version": "SIM-PT v1.0", "clinician_confirmation": "not required", "platform_id": "SURG-41",
     "facility_id": "FAC-ALPHA", "route": "LZ Juniper (fictional) to Role 2 Alpha (fictional)", "lot_id": "LOT-514",
     "supply_action": "none", "id_check": "match", "data_basis": "live", "rank_key": None,
     "released_by": "COORD-02", "plan_status": "RELEASED", "note": "historical seed row"},
]

DATA = {"incidents": INCIDENTS, "evac_requests": REQUESTS, "platforms": PLATFORMS, "platform_feed": FEED,
        "facilities": FACILITIES, "supply_lots": LOTS, "movement_plans": PLANS}


def s(t="string", req=True):
    return {"type": t, "required": req}


def read(coll, where, single=False, order=None, limit=None):
    spec = {"kind": "read", "collection": coll, "where": where}
    if single:
        spec["single"] = True
    if order:
        spec["orderBy"] = [{"column": c, "dir": d} for c, d in order]
    if limit:
        spec["limit"] = limit
    return spec


def w(column, op, param=None, value=None):
    d = {"column": column, "op": op}
    if param is not None:
        d["param"] = param
    else:
        d["value"] = value
    return d


ENDPOINTS = {
    "get-request": (read("evac_requests", [w("request_id", "eq", "request_id")], single=True), {"request_id": s()}),
    "get-incident": (read("incidents", [w("incident_id", "eq", "incident_id")], single=True), {"incident_id": s()}),
    "get-incident-queue": (read("evac_requests", [w("incident_id", "eq", "incident_id")], order=[("seq", "asc")]),
                           {"incident_id": s()}),
    "get-free-platforms": (read("platforms", [w("sector", "eq", "sector"), w("status", "eq", value="available")],
                                order=[("platform_id", "asc")]), {"sector": s()}),
    "get-next-free": (read("platforms", [w("sector", "eq", "sector"), w("status", "eq", value="assigned")],
                           order=[("free_in_minutes", "asc")], limit=1), {"sector": s()}),
    "match-platform": (read("platforms", [w("team", "eq", "team"), w("sector", "eq", "sector"),
                                          w("status", "eq", value="available")],
                            order=[("platform_id", "asc")], limit=1), {"team": s(), "sector": s()}),
    "next-platform": (read("platforms", [w("team", "eq", "team"), w("sector", "eq", "sector"),
                                         w("status", "eq", value="assigned")],
                           order=[("free_in_minutes", "asc")], limit=1), {"team": s(), "sector": s()}),
    "bump-platform": (read("platforms", [w("team", "eq", "team"), w("sector", "eq", "sector"),
                                         w("status", "eq", value="assigned"), w("assigned_tier", "gt", "tier")],
                           order=[("assigned_tier", "desc")], limit=1),
                      {"team": s(), "sector": s(), "tier": s("number")}),
    "get-platform-feed": (read("platform_feed", [w("platform_id", "eq", "platform_id")], single=True),
                          {"platform_id": s()}),
    "get-facility": (read("facilities", [w("facility_id", "eq", "facility_id")], single=True), {"facility_id": s()}),
    "alt-facility": (read("facilities", [w("role_level", "gte", "level"), w("accepting", "eq", value=True),
                                         w("beds_free", "gt", value=0)],
                          order=[("distance_km", "asc")], limit=1), {"level": s("number")}),
    "get-lot": (read("supply_lots", [w("lot_id", "eq", "lot_id")], single=True), {"lot_id": s()}),
    "swap-lot": (read("supply_lots", [w("item_code", "eq", "item_code"), w("verification", "eq", value="verified")],
                      order=[("expiry_date", "desc")], limit=1), {"item_code": s()}),
    "insert-plan": ({"kind": "insert", "collection": "movement_plans",
                     "values": {c["name"]: {"param": c["name"]} for c in SCHEMAS["movement_plans"]}},
                    {c["name"]: ({"type": "number"} if c["type"] == I else s(req=c["name"] in ("plan_id", "request_id")))
                     for c in SCHEMAS["movement_plans"]}),
    "assign-platform": ({"kind": "update", "collection": "platforms",
                         "where": [w("platform_id", "eq", "platform_id")],
                         "set": {"status": {"param": "status"}, "assigned_request": {"param": "assigned_request"},
                                 "assigned_tier": {"param": "assigned_tier"}}},
                        {"platform_id": s(), "status": s(), "assigned_request": s(), "assigned_tier": s("number")}),
    "set-request-status": ({"kind": "update", "collection": "evac_requests",
                            "where": [w("request_id", "eq", "request_id")],
                            "set": {"plan_status": {"param": "plan_status"}}},
                           {"request_id": s(), "plan_status": s()}),
    "requeue-request": ({"kind": "update", "collection": "evac_requests",
                         "where": [w("request_id", "eq", "bumped_request")],
                         "set": {"plan_status": {"value": "REQUEUED"}}},
                        {"bumped_request": s(), "for_request": s(req=False), "platform_id": s(req=False)}),
    "restore-feed": ({"kind": "insert", "collection": "platform_feed",
                      "values": {"platform_id": {"param": "platform_id"}, "feed_status": {"param": "feed_status"},
                                 "reported_at": {"param": "reported_at"}}},
                     {"platform_id": s(), "feed_status": s(), "reported_at": s()}),
}


def run(args):
    r = subprocess.run(["apollo", "--no-input"] + args, capture_output=True, text=True, shell=(os.name == "nt"))
    out = (r.stdout + r.stderr).strip().splitlines()
    print("  " + (out[-1] if out else "(no output)"))
    return r.returncode


def dump():
    os.makedirs(SEED_DIR, exist_ok=True)
    for name, rows in DATA.items():
        with open(os.path.join(SEED_DIR, name + ".json"), "w") as f:
            json.dump(rows, f, indent=1)
    with open(os.path.join(HERE, "schema.json"), "w") as f:
        json.dump(SCHEMAS, f, indent=1)
    with open(os.path.join(HERE, "endpoints.json"), "w") as f:
        json.dump({k: {"spec": v[0], "paramSchema": v[1]} for k, v in ENDPOINTS.items()}, f, indent=1)
    print("seed files written:", sum(len(v) for v in DATA.values()), "rows")


def build():
    dump()
    for name, cols in SCHEMAS.items():
        print("collection", name)
        run(["mockdb", "collections", "create", "--name", name, "--schema", json.dumps({"columns": cols})])
    for name in SCHEMAS:
        print("seed", name)
        run(["mockdb", "seed", "--collection", name, "--file", os.path.join(SEED_DIR, name + ".json")])
    for slug, (spec, params) in ENDPOINTS.items():
        print("endpoint", slug)
        rc = run(["mockdb", "endpoint", "create", "--slug", slug, "--spec", json.dumps(spec),
                  "--param-schema", json.dumps(params)])
        if rc:
            run(["mockdb", "endpoint", "update", slug, "--spec", json.dumps(spec), "--param-schema", json.dumps(params)])


if __name__ == "__main__":
    dump() if "--dump" in sys.argv else build()
