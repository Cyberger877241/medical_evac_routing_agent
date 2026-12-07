# What I would build next with another week

1. **Live re-plan without a new conversation.** Once the engine re-reads `reads:` on a later turn (reported),
   `recheck-status` already turns a stale plan live. Until then, a timed refresh or a feed-version key would do it.
2. **Whole-queue assignment, not just the top N.** Today the queue says who takes the free platforms; next, match
   every ranked request to a specific platform by team, with one read-back for the batch (`batch: true`).
3. **Clear refusal when releasing a plan that cannot be released** (no platform): state the reason and the next
   platform in one line instead of a vague reply.
4. **Approved local rule input.** Let an approved local/service precedence table (evidence rank 1) be loaded as
   data and override SIM-PT v1.0, with its authority and version on every plan.
5. **Real distances and multi-leg routes** (ground → helicopter pickup as a real plan, not a suggestion).
6. **Scripted suite in `bundle/build/scenarios.yaml`** so `apollo regress` re-runs TS-01…TS-12 on every change.
7. **Clinician confirmation loop:** a capability for a clinician to confirm or change a flagged precedence,
   which re-ranks the queue.

# Platform feedback (Apollo-1 Beta)

**What worked well**
- The validator is unusually good: it caught real design errors before any test (unkeyed records, a speakable
  derived id, a `then:` that would never be evaluated, write columns that could be unknown).
- Traces and `apollo thread timeline` explain *why* each line fired — the TS-11 bug was found from one line
  (`judged … refused … r-03` on the second request).
- The mock database with per-conversation overlays made write tests isolated and repeatable.
- `apollo advise` answered a hard identity question correctly and cited the files.

**Confusing or broken**
- **Reads not re-run on a later turn** (reported): a source that recovers mid-conversation cannot be picked up,
  contrary to the `reads:` reference.
- **Partial write after a re-read on the go-ahead turn** (reported): one of three writes landed and the reply
  said both "released" and "not done".
- A mock-DB **500 with the real reason** ("value out of range for type integer") reached the trace only as
  "returned 500"; showing the store's message would have saved an hour.
- The engine silently treats a write whose body names another row's key as acting on that row too; the result
  was a `closed` outcome with no explanation in the timeline.
- `apollo advise` has no `--thread` option, though AGENTS.md says it does.
- `apollo chat` `--json` replies sometimes duplicate a line ("keeps its place in the queue" twice).

**Missing**
- A way to say "re-read this source now" from a capability (or a `refresh:` on a source).
- A per-reply view in the Playground of which declared lines were struck by ship checks and why.
