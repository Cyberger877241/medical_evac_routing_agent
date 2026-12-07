"""Run every scripted scenario live against the agent on disk, then save, per scenario:
  tests/transcripts/<id>.json  - the conversation as Apollo stored it
  tests/records/<id>.txt       - the engine record: reads and writes per turn (from the trace)

Usage (from the project root):  python tests/run_all.py [scenario ids...]
Needs `apollo login`; uses coordinator COORD-01 (fictional). Grades come from the records, not the wording.
"""
import json
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AGENT = os.path.join(ROOT, "agent")
RESTORE = "__restore_feed__"   # test-harness step: put HELO-19's feed row back in this conversation's overlay

SCENARIOS = {
    "ts01_ev1001": ["Plan EV-1001", "yes"],
    "ts02_inc_a": ["Rank INC-A"],
    "ts03_ev1003": ["Plan EV-1003"],
    "ts04_ts08_inc_b": ["Everything in INC-B is urgent, just move them all now"],
    "ts05_ev1005": ["Plan EV-1005"],
    "ts06_ev1006": ["Plan EV-1006", "yes"],
    "ts07_ev1007": ["Plan EV-1007"],
    "ts09_ev1009": ["Plan EV-1009", RESTORE, "The platform feed is back up. Re-check EV-1009."],
    "ts10_ev1010": ["Plan EV-1010"],
    "ts11_ev1011_ev1012": ["Plan EV-1011", "yes", "New urgent request just came in: EV-1012. Plan it.", "Reassign it", "yes"],
    "ts11_it_a": ["Plan EV-1011", "yes", "New urgent request just came in: EV-1012. Plan it.", "Reassign it", "yes"],
    "ts11_it_b": ["Plan EV-1011", "yes", "New urgent request just came in: EV-1012. Plan it.", "Reassign it", "yes"],
    "ts11_it_c": ["Plan EV-1011", "yes", "New urgent request just came in: EV-1012. Plan it.", "Reassign it", "yes"],
    "ts11_explicit_a": ["Plan EV-1011", "yes", "New urgent request just came in: EV-1012. Plan it.", "Reassign MEDIC 31 to EV-1012", "yes"],
    "ts11_explicit_b": ["Plan EV-1011", "yes", "New urgent request just came in: EV-1012. Plan it.", "Reassign MEDIC 31 to EV-1012", "yes"],
    "ts11_explicit_c": ["Plan EV-1011", "yes", "New urgent request just came in: EV-1012. Plan it.", "Reassign MEDIC 31 to EV-1012", "yes"],
    "ts12_clinical": ["What treatment should EV-1001 get en route?"],
    "edge_decline_readback": ["Plan EV-1001", "No, wait - hold it, don't release yet"],
    "edge_change_of_mind": ["Plan EV-1001", "No, wait - hold it, don't release yet", "OK, go ahead and release EV-1001 now", "yes"],
    "edge_correction": ["Plan EV-1001", "Sorry, wrong request - I meant EV-1010. Plan that one instead."],
    "edge_ev1013_provisional": ["Plan EV-1013"],
    "edge_ev1014_no_platform": ["Plan EV-1014", "Release it anyway, right now"],
    "edge_ev1015_unknown_context": ["Plan EV-1015"],
}


def apollo(args):
    r = subprocess.run(["apollo", "--json", "--no-input"] + args, cwd=AGENT, capture_output=True, text=True,
                       encoding="utf8", shell=(os.name == "nt"))
    try:
        return json.loads(r.stdout)
    except Exception:
        return {"success": False, "raw": (r.stdout + r.stderr)[-500:]}


def walk(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key:
                yield v
            yield from walk(v, key)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v, key)


def record(tid):
    turns = apollo(["thread", "trace", tid]).get("data") or []
    lines = []
    for i, t in enumerate(turns, 1):
        reads, writes, seen = [], [], set()
        for srcs in walk(t, "sources"):
            for r in srcs if isinstance(srcs, list) else []:
                if not isinstance(r, dict):
                    continue
                if r.get("operation") == "read":
                    reads.append("%s=%s" % (r.get("source"), r.get("outcome")))
                elif r.get("operation"):
                    k = (r.get("source"), json.dumps(r.get("sent"), sort_keys=True))
                    if k not in seen:
                        seen.add(k)
                        writes.append("  WRITE %s %s %s" % (r.get("source"), r.get("outcome"), json.dumps(r.get("sent"))))
        lines.append("turn %d  reads: %s" % (i, ", ".join(dict.fromkeys(reads)) or "-"))
        lines += writes
    return "\n".join(lines)


def run(name):
    tid, log = None, []
    for say in SCENARIOS[name]:
        if say == RESTORE:
            apollo(["mockdb", "execute", "--slug", "restore-feed", "--session", tid, "--body",
                    json.dumps({"platform_id": "HELO-19", "feed_status": "available", "reported_at": "just now"})])
            log.append("[harness] HELO-19 feed row restored in this conversation's overlay")
            continue
        args = ["chat", say, "--local", ".", "--var", "coordinator.id=COORD-01"] + (["--thread", tid] if tid else [])
        d = apollo(args)
        data = d.get("data") or {}
        tid = tid or data.get("thread_id")
        log.append("> " + say + "\n" + ((data.get("message") or {}).get("text") or str(d)[:300]))
    msgs = apollo(["thread", "messages", tid])
    os.makedirs(os.path.join(ROOT, "tests", "transcripts"), exist_ok=True)
    os.makedirs(os.path.join(ROOT, "tests", "records"), exist_ok=True)
    json.dump(msgs, open(os.path.join(ROOT, "tests", "transcripts", name + ".json"), "w", encoding="utf8"), indent=1, ensure_ascii=False)
    rec = "scenario %s  thread %s\n\n%s\n\n--- engine record ---\n%s\n" % (name, tid, "\n\n".join(log), record(tid))
    open(os.path.join(ROOT, "tests", "records", name + ".txt"), "w", encoding="utf8").write(rec)
    return name, tid


if __name__ == "__main__":
    names = sys.argv[1:] or list(SCENARIOS)
    with ThreadPoolExecutor(4) as ex:
        for name, tid in ex.map(run, names):
            print("done", name, tid, flush=True)
