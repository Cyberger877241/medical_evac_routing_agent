# What I would build next with another week

1. **Live re-plan when a source returns.** When a dead dependency (the platform status feed) comes back
   mid-conversation, the stale plan should turn live in the same conversation. The `recheck-status` capability is
   already written for this; it is blocked by an Apollo engine fault I reported (a source is not re-read on a later
   turn). Once that is fixed I would prove it with TS-09, and until then I would test a workaround such as keying the
   feed read by a feed-version value.
2. **Overwhelm the agent with patients under stricter time limits.** I would stress-test the desk with much larger
   casualty surges (dozens of requests per incident, several incidents at once) and tighter time standards, to show
   that the ranking stays correct, that every position keeps its reason, and that the agent keeps deciding instead of
   stalling. This also means widening the ranking key's arrival tie-break beyond nine requests per incident, and
   running `apollo evaluate` with simulated coordinators who push hard for shortcuts.
3. **Clinician confirmation loop.** A clinician confirms or changes a flagged precedence (provisional, conflicting or
   unknown context), the change is recorded with their name, and the queue re-ranks automatically.
4. **Whole-queue assignment.** Match every ranked request to a specific platform by crew, with one read-back for
   the batch, instead of only naming who takes the free platforms now.
5. **Scripted regression suite.** Put TS-01 to TS-12 in `bundle/build/scenarios.yaml` so `apollo regress` re-runs
   them on every change and the engine's own judge grades them.

# Platform feedback (Apollo-1 Beta)

**What worked well**
- The validator caught real design errors before any test: records with no key, a spoken derived ID, a `then:` that
  would never be evaluated, and write columns that could be unknown.
- Traces and `apollo thread timeline` explain why each line fired. The hardest TS-11 bug was found from one trace
  line showing the bump rule refused on the second request.
- The mock database with a private overlay per conversation made write tests isolated and repeatable.
- `apollo advise` answered a hard record-identity question correctly and cited the files.

**Confusing or broken**
- **A source is not re-read on a later turn** (reported to AUI). A source that recovers mid-conversation cannot be
  picked up, which contradicts the `reads:` reference.
- **Partial write after a re-read on the go-ahead turn** (reported). One of three writes landed, and the reply said
  both "released" and "not done".
- A mock-database 500 with a clear reason ("value out of range for type integer") reached the trace only as
  "returned 500"; showing the store's message would have saved about an hour.
- A write whose body named another row's key silently made that row a second subject of the action. The result was
  a `closed` outcome with no explanation in the timeline.
- The reply writer sometimes rewords a declared line in a misleading way (in one TS-11 run it said "request EV-1012
  is carrying" instead of "MEDIC 31 is carrying"). Marking the line `say_role: exact` stopped the line being said at
  all, so I kept the original line.
- `apollo advise` has no `--thread` option, although the checkout's AGENTS.md says it does.
- Replies sometimes repeat a sentence ("keeps its place in the queue" twice).

**Missing**
- A way to say "re-read this source now" from a capability, or a `refresh:` setting on a source.
- A view in the Playground of which declared lines the ship checks struck from a reply, and why.
