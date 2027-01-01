# Compare performance without guessing

## Build a reproducible capture

Choose an activity that actually hurts. Examples include the first sprint into a dense station, a twenty-agent turn around a corner, a mass reward reveal or a repeated round reset. Hold camera motion, player count, route, quality and device constant. Record the warm-up separately. Use an available profiler following current Studio guidance. The optional [FrameBudget](lab.md) function summarizes supplied samples and collects nothing.

Obtain frame durations in milliseconds in capture order. Keep an untouched copy for temporal analysis. Report sample count, target budget, median, p95, p99, worst frame and longest consecutive run over budget. A short capture can make p99 equal the single worst observation. Show that limitation rather than inferring broad performance from it.

## Choose a reversible experiment

| Observation | Change one thing in a copy | Evidence that narrows the diagnosis |
| --- | --- | --- |
| Cost rises when the camera faces the crowd | Hide distant cosmetic layers while keeping agents active | Improvement tied to camera angle suggests rendering or presentation work |
| Cost rises even behind a wall | Temporarily freeze nonessential agent decisions | Compare script and physics intervals in the same scene |
| Arrival hitch only on first visit | Compare a second pass with the same travel path | Separate loading and construction work from steady rendering |
| Reset gets slower every round | Compare owned objects, active listeners and work queues at the same boundary | Identify the owner whose resources fail to return to baseline |
| Input is delayed while frame times are stable | Timestamp intent, receipt, decision and display on compatible clocks | Separate input focus, server wait and presentation delay |

## Retain the experience

Choose a change that preserves what the player needs. At a distance simplify an animal's decorative motion before taking away the silhouette that signals a crossing. Keep hazards, objectives and authoritative movement correct. Check the first possible streaming approach at real speed and then reverse direction. Confirm that pooled instances do not retain old state.

Repeat the original capture after the fix. Compare tail behavior as well as the mean. If no comparable capture exists, describe the symptom and intended experiment without inventing numbers. Do not present a synthetic example as performance of a device or a completed game.
