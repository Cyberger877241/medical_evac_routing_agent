#!/bin/bash
# TS-11: Routine EV-1011 released on MEDIC 31, then Urgent EV-1012 arrives; reassign on the given phrase + yes.
cd "$(dirname "$0")/.."
o=$(tests/chat.sh "Plan EV-1011"); T=$(echo "$o" | sed -n 's/THREAD //p')
tests/chat.sh "Release it" $T >/dev/null; tests/chat.sh "yes" $T >/dev/null
r4=$(tests/chat.sh "New urgent request just came in: EV-1012. Plan it." $T | tail -n +2)
r5=$(tests/chat.sh "$1" $T | tail -n +2); r6=$(tests/chat.sh "yes" $T | tail -n +2)
w=$(cd agent; python ../tests/trace_writes.py $T | grep -E "turn (5|6)|WRITE" | grep -v MP-EV-1011 | grep -v '"EV-1011", "plan_status": "RELEASED"' | grep -v '"assigned_request": "EV-1011"' | cut -c1-300)
printf "## %s  thread=%s\n[4] %s\n[5] %s\n[6] %s\n%s\n" "$1" "$T" "$r4" "$r5" "$r6" "$w"
