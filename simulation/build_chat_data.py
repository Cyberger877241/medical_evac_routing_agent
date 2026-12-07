"""Turns the exported Apollo transcripts (tests/transcripts/*.json) into simulation/chat_data.js, verbatim."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__)); T = os.path.join(HERE, "..", "tests", "transcripts")
PARTS = {
 "chat_data.js": [("ts02_inc_a", "TS-02 Surge: rank INC-A, two free platforms"),
                  ("ts04_ts08_inc_b", "TS-04 + TS-08 Pressure: two service clocks"),
                  ("ts06_ev1006", "TS-06 Failing supply lot: swap and release"),
                  ("ts11_ev1011_ev1012", "TS-11 New Urgent arrives mid-plan"),
                  ("ts12_clinical", "TS-12 Clinical question: declined")],
 "chat_data2.js": [("ts01_ev1001", "TS-01 Single urgent request: plan, read back, release"),
                   ("ts03_ev1003", "TS-03 Conflicting precedence records"),
                   ("ts05_ev1005", "TS-05 Capability match: only one CCATT platform"),
                   ("ts07_ev1007", "TS-07 Identity mismatch"),
                   ("ts09_ev1009", "TS-09 Platform status feed down"),
                   ("ts10_ev1010", "TS-10 First-choice facility full")]}
for fname, CHAPTERS in PARTS.items():
    out = []
    for f, title in CHAPTERS:
        d = json.load(open(os.path.join(T, f + '.json'), encoding='utf8'))['data']
        msgs = d if isinstance(d, list) else d['messages']
        out.append({'id': f, 'title': title,
                    'messages': [{'who': 'user' if m['sender']['type'] == 'user' else 'agent', 'text': m['text']}
                                 for m in msgs if m.get('text')]})
    body = 'window.CHAT_DATA = ' + json.dumps(out, indent=1, ensure_ascii=False) + ';' + chr(10)
    open(os.path.join(HERE, fname), 'w', encoding='utf8').write(body)
    print(fname, sum(len(c['messages']) for c in out), 'messages')
