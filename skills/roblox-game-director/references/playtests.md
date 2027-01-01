# Playtest recipes

Select a small set of cases likely to change the implementation. Decide the success condition before playing. When tools are missing, supply the unrun procedure. Never turn a proposed threshold into a measured result.

| Change | Normal case | Break it | Recovery to confirm |
| --- | --- | --- | --- |
| New map | Follow the intended first route without hints | Turn the camera into walls, walk edges and test reverse travel | Return or respawn facing a valid route |
| Race | Pass gates in order, cross finish once | Skip the penultimate gate or reverse across finish | A valid next lap counts exactly once |
| Observation deck | See near and far silhouettes from center | Stand at both ends with a second player and a moving target | An alternative clear viewing position exists |
| Obby | Make the jump with the target controls | Miss on the outside edge during a moving phase | Checkpoint restores support and orientation |
| Reward | Complete an eligible action | Repeat the request during a pending response | One durable result and consistent UI |
| Interaction | Open, use and close the object | Remove it while open or respawn | No stuck camera, focus, prompt or duplicated input |
| Co-op | Finish together | Disconnect the current owner mid-task | Remaining players can resume or safely reset |
| HUD | Read and use controls on the intended device | Long labels, smallest supported viewport, overlapping notifications | Dismissal restores focus and the world remains usable |

## Reproduce and compare

For visual work, record the same camera transform, field of view, viewport, graphics level and time of day. Compare arrival, the busiest decision and recovery. Inspect at actual output size. A clear aerial screenshot can hide a blocked ground route.

For repeated actions, capture the relevant instance count, resource balance or event count before and after a fixed sequence. Repeat after the fix. A quiet console alone does not prove correct behavior.

Report each important finding in plain language. Include the setup, observation, correction, rerun and remaining gap when relevant. Example — “From the left station the sign covered the far gate. I moved the sign outward and checked the same camera again. The gate is clear. A full server was not tested.” Only use results you actually obtained.
