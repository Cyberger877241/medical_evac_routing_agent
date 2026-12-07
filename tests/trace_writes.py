"""Print, per turn, the sources read (with outcome) and the writes sent, from an Apollo thread trace.

Usage (from the agent checkout):  python ../tests/trace_writes.py <thread-id>
Grades come from this engine record, not from the reply wording.
"""
import json
import subprocess
import sys

tid = sys.argv[1]
raw = subprocess.run(["apollo", "--json", "thread", "trace", tid], capture_output=True, text=True,
                     shell=True).stdout
turns = json.loads(raw).get("data") or []


def walk(o, key):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == key:
                yield v
            yield from walk(v, key)
    elif isinstance(o, list):
        for v in o:
            yield from walk(v, key)


for i, t in enumerate(turns, 1):
    print("--- turn", i)
    reads = []
    for srcs in walk(t, "sources"):
        for r in srcs if isinstance(srcs, list) else []:
            if isinstance(r, dict) and r.get("operation") == "read":
                reads.append("%s=%s" % (r.get("source"), r.get("outcome")))
    print("  reads :", ", ".join(dict.fromkeys(reads)) or "-")
    seen = set()
    for srcs in walk(t, "sources"):
        for r in srcs if isinstance(srcs, list) else []:
            if isinstance(r, dict) and r.get("operation") not in (None, "read"):
                key = (r.get("source"), json.dumps(r.get("sent"), sort_keys=True))
                if key in seen:
                    continue
                seen.add(key)
                print("  WRITE :", r.get("source"), r.get("outcome"), r.get("status"), json.dumps(r.get("sent"))[:600])
