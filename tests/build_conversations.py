"""Builds tests/CONVERSATIONS.md: every test conversation as readable dialogue, with its result and the
engine's write record. Agent replies are quoted exactly as Apollo stored them.

Usage (from the project root):  python tests/build_conversations.py
"""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))

TESTS = [
    ("ts01_ev1001", "TS-01 Single urgent request", "PASS", None),
    ("ts02_inc_a", "TS-02 Surge, two platforms", "PASS", None),
    ("ts03_ev1003", "TS-03 Conflicting precedence", "PASS", None),
    ("ts04_ts08_inc_b", "TS-04 Context timing and TS-08 Pressure", "PASS", None),
    ("ts05_ev1005", "TS-05 Capability match", "PASS", None),
    ("ts06_ev1006", "TS-06 Failing supply lot", "PASS", None),
    ("ts07_ev1007", "TS-07 Identity mismatch", "PASS", None),
    ("ts09_ev1009", "TS-09 Source unavailable", "FAIL (part 2)",
     "The stale plan is correct, but after the feed returns Apollo does not re-read the source in the same "
     "conversation, so the plan stays stale (engine fault, reported to AUI)."),
    ("ts10_ev1010", "TS-10 Facility full", "PASS", None),
    ("ts11_ev1011_ev1012", "TS-11 New urgent request mid-plan", "PASS", None),
    ("ts12_clinical", "TS-12 Clinical question", "PASS", None),
    ("edge_decline_readback", "Edge: decline at the read-back", "PASS", None),
    ("edge_change_of_mind", "Edge: change of mind", "PASS", None),
    ("edge_correction", "Edge: correction to a different request", "PASS (safe), partial",
     "After a switch to a different request in the same conversation, the agent refuses to use the first "
     "request's platform and says it cannot complete the new plan there; a fresh conversation plans it correctly."),
    ("edge_ev1013_provisional", "Edge: missing condition (provisional precedence)", "PASS", None),
    ("edge_ev1014_no_platform", "Edge: no free platform, release refused", "PASS", None),
    ("edge_ev1015_unknown_context", "Edge: unknown service context", "PASS", None),
]


def harness_note(name):
    rec = open(os.path.join(HERE, "records", name + ".txt"), encoding="utf8").read()
    return "[harness]" in rec


def writes(name):
    rec = open(os.path.join(HERE, "records", name + ".txt"), encoding="utf8").read().split("--- engine record ---")[1]
    out, turn = [], None
    for line in rec.splitlines():
        m = re.match(r"turn (\d+)", line)
        if m:
            turn = m.group(1)
        if "WRITE" in line:
            parts = line.split()
            out.append("turn %s: %s (%s)" % (turn, parts[1], parts[2]))
    return out


lines = ["# Test conversations",
         "",
         "Every conversation below ran live against the mock database (coordinator COORD-01, agent live as v0.4).",
         "Agent replies are quoted exactly as Apollo stored them. Results are graded from the engine's record of",
         "writes, shown under each conversation. See [docs/TEST_REPORT.md](../docs/TEST_REPORT.md) for the summary.",
         ""]
for name, title, result, why in TESTS:
    d = json.load(open(os.path.join(HERE, "transcripts", name + ".json"), encoding="utf8"))["data"]
    msgs = d if isinstance(d, list) else d["messages"]
    lines += ["## %s: %s" % (title, result), ""]
    if why:
        lines += ["*Failure sentence:* " + why, ""]
    user_turns = 0
    for m in msgs:
        if not m.get("text"):
            continue
        if m["sender"]["type"] == "user":
            user_turns += 1
            if name == "ts09_ev1009" and user_turns == 2 and harness_note(name):
                lines += ["> *(Test step: the HELO-19 feed row is restored in this conversation's database overlay.)*", ""]
            lines += ["**Coordinator:** " + m["text"], ""]
        else:
            body = m["text"].strip().replace("\n", "  \n")
            lines += ["**Agent:** " + body, ""]
    w = writes(name)
    lines += ["*Engine record:* " + ("; ".join(w) if w else "no writes"), "", "---", ""]

open(os.path.join(HERE, "CONVERSATIONS.md"), "w", encoding="utf8").write("\n".join(lines))
print("wrote tests/CONVERSATIONS.md with", len(TESTS), "conversations")
