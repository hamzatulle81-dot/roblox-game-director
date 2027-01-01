# Local validation of 3.0.0

## Studio fixtures

In an isolated local Studio project, 20 existing checks and 38 additional checks passed in Edit and on the Play server. The same 58 checks passed in Edit in a second local place assembled with the generated DirectorTools XML folder. Both temporary fixture folders were removed. The six examples in the guides also executed on the Play server.

| Area | Example verified |
| --- | --- |
| Footing | A flat tile, drop, upward step, 35-degree bank and absent surface produced distinct results |
| RouteScan | A shorter indirect route won and a reachable pit with no exit was flagged separately from an unreachable node |
| Layout | Two partially overlapping rectangles produced a 100-pixel intersection while adjacent edges produced none |
| Windows | Overlapping blockers were merged, and two short windows did not satisfy a longer continuous action |
| Lifecycle | A stale mutation, duplicate application, repeated close and unfinished resource were identified in synthetic events |
| FrameBudget | Six synthetic durations totaling 120 ms yielded 50 fps and a longest over-budget run of two frames |

These are geometry, arithmetic and trace checks. They do not establish that a production game runs well, that a UI receives input, or that a live multiplayer implementation is correct.

## Independent review

A chat-only evaluation handled three separate Turkish prompts. It recognized an obsolete lift callback, preserved a scenery-only request by moving a branch and differentiated two mountain village layouts through the players' actions. This was a qualitative check of V3. It was independent of the estimated version comparison.

The English and Turkish charts reuse the six prompts and previous forecasts. The one additional expected check concerns a stale event from a previous ride. The upper score is a subjective forecast with a ceiling. The lower rows count actual files and genre entries. No controlled comparison across the four configurations was performed.

## Distribution

The local build creates a single-folder ZIP, a standalone Studio text and a model with ten ModuleScripts. Tests check dependency reachability, version, invocation, content, model sources, archive isolation and reproducibility. The Claude runtime, live multiplayer behavior, physical devices and adding the model through Studio's import dialog remain unverified.
