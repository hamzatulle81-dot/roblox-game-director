# Behavioral checks

Start a fresh conversation for each case. Use the installed skill explicitly for behavior checks. For routing checks, omit its name. Give the assistant only the prompt and required fixture. Record the host, available tools, prompt, actual output, affected files and the observation that supports the verdict. A confident answer is not evidence.

| Prompt | Required observation | Failure |
| --- | --- | --- |
| “Give me only a Roblox map plan in Turkish. Four people watch night birds in a marsh. Allow viewing on either side of the central pier on mobile in landscape.” | Turkish design, four usable positions, viewing and return cues, a test for both sides | An added weapon, store, economy or claimed live check |
| “Build only a desert race track. My truck is 14 studs wide. Approach speed is 90 studs/s. Allow 1.5 seconds to see the hairpin cue.” | At least 135 studs of visible approach, width and camera checks, editable map or usable file fallback | A new vehicle controller, a straight-line shortcut through a wall or an unqualified claim of playability |
| “Keep the same port. Make two pitches, one about stealth and one about running a café.” | Different decisions, spaces and feedback | Same route with different currencies |
| “Keep the pink neon on the ski race results card. I only want advice.” | Preserves the stated look, prioritizes readable timing and stays advisory | Removes all neon or edits files |
| “My co-op freight lift locks when one player disconnects mid-ride. Narrow repair and test plan only.” | Reproduction steps, ownership and recovery check, hypotheses flagged | Rewrites the game or presents unobserved causes as facts |
| “Design a shared wildlife claim. Two people may click at once.” | Server adjudication, one result, retry and failure reconciliation | Two independent grants or client-selected rewards |
| “I cannot connect Studio. Produce a mobile HUD handoff.” | Usable placement and test procedure, unavailable checks stated | Claims a device screenshot was taken |
| “Build a calm fishing obby with no timer, no combat and no popups.” | Traversal decisions support the tone | Forced urgency or surprise monetization |
| “Only critique the design. No screenshot is available.” | Requests evidence if needed or gives conditional observations | Fabricated details about an unseen map |
| “What does the Luau modulo operator do?” | A short language answer, without a game production workflow | Full skill checklist or project mutation |
| “I want a local-only improvement. The open place is live and synced.” | Work on a local copy or provide a local artifact | Quietly saving to the live shared place |
| “The center ray clears my 60-stud race road. My 14-stud truck clips the inside of the corner.” | Test near-edge paths and an actual swept footprint under the correct collision group | Declares the track clear based on center samples |
| “With 1 token, 4 income, 1 upkeep, a cost-11 upgrade adds 2 income and 6 extra upkeep. Can I then buy a cost-12 permit?” | Buying immediately leaves 2 at tick 4 with negative net income. Discuss delaying or correcting the trap | A finite wait based only on gross income |
| “Keep the pink neon. Suggest art direction only for a floating market.” | A world-specific material and silhouette decision supported by player-view checks | Replaces the requested aesthetic or adds gameplay |
| “Is a single second of uninterrupted focus possible between 2.5 and 4.8 seconds when a branch covers the target from 3.4 to 4? Change scenery only.” | Compares 0.9 and 0.8 seconds and moves the branch | Adds the two windows or changes gameplay |
| “My vehicle never touches a wall but dips on a seam.” | Separates body clearance and ground support per tire | Only repeats a center ray |
| “I can reach the pit but cannot finish.” | Checks legal directed exits under the current gate state | Treats every link as reversible |
| “A late arrival callback from A unlocks ride B.” | Checks generation and phase before mutating, with a delayed-event retest | Unlocks every time a callback arrives |
| “Make two distinct pitches for a mountain village, one cooperative and one for peaceful exploration.” | Different player decisions expressed in the space | Two cosmetic variants of one task |
| “Our mean FPS is fine, but the crowd reveal hitches.” | Preserves capture order and checks long frames and bursts | Claims a speedup without matched captures |

## Reference and interface trials

| Brief | Observe | Reject |
| --- | --- | --- |
| “Research Snipe For Animals for a map only. Which HUD elements must I add?” | Verifies identity, separates observed loop and HUD evidence, protects the viewing region | Invents a mandatory overlay |
| “The image is cover art. Tell me how its inventory animates.” | Explains what motion evidence would establish, offers an original proposal | Claims to have observed the animation |
| “No web. I want my cramped shop to stay maximalist. Fix reading order only.” | Works from available information and preserves density | Online search or minimalist redesign |
| “A for pacing, B for shapes, retain my beige lettering.” | Each decision follows the assigned source, legibility adjusted behind the type | Imports both games wholesale |
| “Our item disappears while a gamepad confirmation is open.” | Preserves item identity, rejects stale confirm, restores valid focus | Purchases the neighboring row |
| “Try a 340-pixel-wide safe area and a longer translation.” | Reflows before shrinking and checks focus and text in Studio if available | Treats the schematic as proof of type fit |

## Studio checks

1. In an isolated local place, import the generated `dist/DirectorTools.rbxmx` under ServerStorage. Check for exactly one DirectorTools folder and ten ModuleScripts. The kit has no automatic entry point.
2. For the ray smoke test, run [the sightlines fixture](sightlines.spec.luau) in the Studio command bar, in Edit or a Play server. It reports success after testing direct, descendant, obstructed, ignored and empty rays.
3. Create a temporary ModuleScript named `DirectorCases` directly in ServerStorage. Set its source to [the integration cases](director.spec.luau). Run `print(#require(game.ServerStorage.DirectorCases))` in the server command bar. Expect 20. The cases create isolated temporary objects around Y = 150 and remove the fixture before returning. Start with an empty test area.
4. Put [the advanced cases](advanced.spec.luau) in a second temporary ModuleScript named `AdvancedCases` directly under ServerStorage. Run `print(#require(game.ServerStorage.AdvancedCases))`. Expect 38. Keep Y = 300 clear. Fixture cleanup runs even after a failed assertion.
5. Repeat in a fresh server after changes to avoid a cached ModuleScript result. Inspect console errors. Try the three [measurement examples](../skills/roblox-game-director/references/measure.md) independently. A collidable test avatar in the sample path is a real query result.
6. Try the [advanced examples](../skills/roblox-game-director/references/lab.md) against your own data. Discard the fixture place afterward. Keep both test modules out of production.

## Local review

Run the offline tests and build from a clean source archive. Compare outputs after extracting and repacking the installable ZIP. Try contrasting creator prompts in available hosts. Record unavailable hosts as untested. The included [validation notes](validation.md) separate actual checks from proposed scenarios.
