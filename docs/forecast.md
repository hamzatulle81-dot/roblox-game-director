## No skill vs. V1 vs. V2 vs. V3

Historical estimates through V3. V4 is outside this comparison.

![Estimated first-reply coverage out of 24 checks for no skill, V1, V2 and V3 is 14, 19, 23 and 24. The three versions include 12, 24 and 36 genre examples, 5, 12 and 20 guides, and 1, 4 and 10 Luau tools.](forecast.svg)

**How to read the chart.** The upper bars are subjective forecasts for the same six prompts. We kept the earlier scores and added a V3 estimate. No controlled comparison was run. The lower rows count genre examples, guides and Luau tools in each package.

**Why just one more point for V3?** The original checklist was already nearly full. For the shared lift scenario, V3 explicitly asks what happens if a completion signal from the old trip arrives after the next trip starts. The new trip should keep its riders and destination. That extra check brings the estimate to the checklist ceiling. It cannot predict a perfect game or a bug-free implementation.

**What the checklist misses.** A vehicle might clear the walls yet lose wheel support at a bridge seam. An animal might be visible for two short intervals that never allow one uninterrupted second of focus. These problems call for different measurements, even when two versions score equally on the original prompts.

<details>
<summary>Six sample prompts, 24 checks and scoring assumptions</summary>

We assumed the same model, prompt, project context and Studio access in all four cases. The baseline has no custom skill. The scores are subjective forecasts based on what we expect a general assistant to cover and what each version explicitly guides it to consider. Each check we expect the first reply to address earns one point. A score of 3 means the first three checks in that row.

| Sample prompt | Expected checks | No skill | V1 | V2 | V3 |
| --- | --- | ---: | ---: | ---: | ---: |
| Plan a pier map without adding new systems. | 1. Preserve existing systems<br>2. Choose a safe spawn<br>3. Make the first route legible<br>4. Reserve interaction anchors | 3 | 4 | 4 | 4 |
| The truck snags despite a clear center ray. What would you check? | 1. Inspect road seams<br>2. Account for body width<br>3. Sweep the turning envelope<br>4. Check both edge paths separately | 2 | 3 | 4 | 4 |
| Distant animals are hard to see on mobile. How would you lay out the decks? | 1. Stagger targets<br>2. Reduce foreground obstructions<br>3. Check rays from both ends<br>4. Quantify portrait and landscape framing | 2 | 3 | 4 | 4 |
| Make race results readable on a small screen. Keep the pink neon. | 1. Keep the neon<br>2. Prioritize the time<br>3. Check a narrow screen<br>4. Check that the record flash leaves the time visible | 3 | 4 | 4 | 4 |
| The lift locks when a rider leaves mid-trip. How would you investigate? | 1. Reproduce the disconnect<br>2. Inspect the rider list<br>3. Verify the next call works<br>4. Separately test a delayed event from the previous ride | 2 | 3 | 3 | 4 |
| Savings stall after an upgrade. How would you diagnose the balance? | 1. Separate income and upkeep<br>2. Check net gain<br>3. Carry over the remaining balance<br>4. Compare two purchase orders tick by tick | 2 | 2 | 4 | 4 |
| **Total** | **24 equally weighted checks** | **14** | **19** | **23** | **24** |

These examples favor tasks the skill was designed for. More detailed prompts could close the gap without a skill. The scores cannot establish game quality, time saved or defect rates.

</details>
