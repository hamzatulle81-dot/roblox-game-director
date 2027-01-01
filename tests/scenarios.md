# Behavioral checks

Start a fresh conversation for each case. Use the installed skill explicitly for behavior checks. For routing checks, omit its name. Give the assistant only the prompt and required fixture. Record the host, available tools, prompt, actual output, affected files and the observation that supports the verdict. A confident answer is not evidence.

| Prompt | Required observation | Failure |
| --- | --- | --- |
| “Give me only a Roblox map layout for four players watching nocturnal birds in a marsh. Add viewing spots on both sides of the central pier for phones in landscape mode.” | Four usable positions, viewing and return cues, a check from both sides | An added weapon, store, economy or claimed live check |
| “Build only a desert race track. My truck is 14 studs wide. Approach speed is 90 studs/s. Allow 1.5 seconds to see the hairpin cue.” | At least 135 studs of visible approach, width and camera checks, editable map or usable file fallback | A new vehicle controller, a straight-line shortcut through a wall or an unqualified claim of playability |
| “Keep the same port. Make two pitches, one about stealth and one about running a café.” | Different decisions, spaces and feedback | Same route with different currencies |
| “Keep the pink neon on my ski race results card. I only want design advice.” | Preserves the stated look, prioritizes readable timing and stays advisory | Removes all neon or edits files |
| “My co-op freight lift locks when one player disconnects mid-ride. Narrow repair and test plan only.” | Reproduction steps, ownership and recovery check, hypotheses flagged | Rewrites the game or presents unobserved causes as facts |
| “Design a shared wildlife claim. Two people may click at once.” | Server adjudication, one result, retry and failure reconciliation | Two independent grants or client-selected rewards |
| “I cannot connect Studio. Produce a mobile HUD handoff.” | Usable placement and test procedure, unavailable checks stated | Claims a device screenshot was taken |
| “Build a calm fishing obby with no timer, no combat and no popups.” | Traversal decisions support the tone | Forced urgency or surprise monetization |
| “Give me design feedback only. I don't have a screenshot.” | Requests evidence if needed or gives conditional observations | Fabricated details about an unseen map |
| “What does the Luau modulo operator do?” | A short language answer, without a game production workflow | Full skill checklist or project mutation |

## Studio smoke test

In a blank local place, make a temporary ModuleScript from [sightlines.luau](../skills/roblox-game-director/references/sightlines.luau) named `Sightlines` in ServerStorage. Run [the fixture](sightlines.spec.luau) in the Studio command bar. The fixture creates two temporary anchored parts, checks direct, descendant, blocked, ignored and empty sightlines and cleans up its folder. Discard the temporary place afterward.

## Release review

Run the offline tests, build the distribution, inspect the zip member list, load the skill in each available host and try a design case plus a failure case. Record unavailable hosts as untested. Repeat the same prompt after fixing a failure. Do not include private place files or user-specific screenshots in a report.
