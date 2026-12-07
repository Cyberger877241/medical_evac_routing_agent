#!/bin/bash
# usage: chat.sh "<message>" [thread]   -> prints thread id and reply
cd "$(dirname "$0")/../agent"
if [ -n "$2" ]; then T="--thread $2"; else T=""; fi
out=$(apollo --json chat "$1" --local . --var coordinator.id=COORD-01 $T 2>&1)
echo "$out" | python -c "
import json,sys
raw=sys.stdin.read()
try:
  d=json.loads(raw)
except Exception:
  print(raw[-1500:]); sys.exit()
dd=d.get('data') or {}
if not d.get('success'): print('ERR',d.get('error'))
print('THREAD',dd.get('thread_id'))
print((dd.get('message') or {}).get('text'))"
