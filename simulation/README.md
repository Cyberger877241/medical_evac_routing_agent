# 3D simulation (split screen): all 12 test scenarios

- **Left:** the real conversations with the live Apollo agent (v0.4), exported verbatim from `tests/transcripts/` and typed out.
- **Right:** a 3D sector built from the supplied `Military_Free_glb` models (helicopters, Humvee, tents, radio station,
  tower, generator, supply boxes, barriers) acting out each decision. The REACH 21 fixed-wing aircraft is built
  from simple shapes, because the asset pack has no plane. HUD panels show the plan or queue with reasons, sector
  status, and the **engine's write record** after each "yes".

| Video | Chapters | Length |
|---|---|---|
| `../DEMO/MediVector_simulation_full.mp4` | Part 1 followed by Part 2 (all 12 tests) | about 4 min 20 s |
| `MediVector_simulation_part1.mp4` (`index.html`) | TS-02 surge, TS-04 + TS-08 two clocks under pressure, TS-06 failing supply lot, TS-11 urgent arrival and reassignment, TS-12 clinical decline | about 2 min 9 s |
| `MediVector_simulation_part2.mp4` (`index2.html`) | TS-01 plan, read-back and release, TS-03 conflicting records, TS-05 CCATT-only match, TS-07 identity mismatch, TS-09 feed down (part 2 shown as not achieved: engine fault), TS-10 facility full | about 2 min 12 s |
| `MediVector_clip_5s.mp4` (`clip.html`) | 5-second demo clip: helicopter in flight, Humvee loading a patient | 5 s |

```powershell
python -m http.server 8765            # from the project root; then open http://127.0.0.1:8765/simulation/index.html or index2.html
python simulation/build_chat_data.py  # refresh both chat files from tests/transcripts/
python simulation/record.py --page index.html --out MediVector_simulation_part1.mp4
python simulation/record.py --page index2.html --out MediVector_simulation_part2.mp4
```
The scene animation is illustrative; the decisions, IDs and wording come from the agent's real runs.
