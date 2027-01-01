# Roblox Game Director

[Skill](skills/roblox-game-director/SKILL.md) · [Estimated comparison](#no-skill-vs-v1-vs-v2) · [Evaluation prompts](tests/scenarios.md) · [MIT](LICENSE)

A portable skill for directing Roblox projects in **Claude Code, Claude, Codex and Roblox Studio Assistant**. It translates a brief into player decisions, spatial cues and observable checks. It works with the tools your assistant already has.

> “Build a race map through a fishing port. Keep the existing truck. No new scripts.”

The truck's turning envelope determines street width. A crane above the roofs marks the hairpin before the driver commits. The route check covers the inside rear wheel and the chase camera. The deliverable stays a map.

> “Use the same port for a quiet two-player photography game.”

The crane now frames a changing reflection. Offset two viewing platforms so neither player blocks the other. Test both viewpoints at the busiest moment.

## Install

[Download the skill ZIP](https://github.com/hamzatulle81-dot/roblox-game-director/releases/latest/download/roblox-game-director.zip) · [Download the Studio Assistant body](https://github.com/hamzatulle81-dot/roblox-game-director/releases/latest/download/studio.md)

Use the folder [skills/roblox-game-director](skills/roblox-game-director) intact. If an installation with that name already exists, compare your edits before replacing it.

| Host | Setup | Example invocation |
| --- | --- | --- |
| [Claude Code](https://code.claude.com/docs/en/skills) | Copy the folder into `~/.claude/skills/` or your project's `.claude/skills/` | `/roblox-game-director Design a two-player puzzle room.` |
| [Codex](https://developers.openai.com/codex/skills/) | Install the folder in your skills directory, for example `~/.codex/skills/` on Codex desktop or `.agents/skills/` in a project | `$roblox-game-director Review this obby from the checkpoint camera.` |
| [Claude web or desktop](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | Upload the built `roblox-game-director.zip` in the skills or plugin manager | Ask Claude to use Roblox Game Director |
| Roblox Studio Assistant with personal skills | Build the bundle below. Use `roblox-game-director` as the name, the description from SKILL.md and `dist/studio.md` as the body | Ask Studio Assistant to use `roblox-game-director` |

The upload ZIP contains a single skill folder. GitHub's repository ZIP also contains development files and is unsuitable for direct skill upload. Restart the host or start a fresh session if discovery has not refreshed.

## What it covers

- [12 genre prompts](skills/roblox-game-director/references/genres.md) pair a player decision with a cue and a possible failure.
- [World and camera](skills/roblox-game-director/references/world.md) covers approach speed, sightlines, clearance, model details and editable handoff. An optional [Luau helper](skills/roblox-game-director/references/sightlines.luau) samples queryable obstructions.
- [Feel and UI](skills/roblox-game-director/references/feel.md) covers commitment timing, focus, feedback and touch reach.
- [Systems](skills/roblox-game-director/references/systems.md) follows ownership, concurrency, lifecycle and profiling.
- [Playtest recipes](skills/roblox-game-director/references/playtests.md) pair normal actions with failure and recovery.

The skill does not install a Studio bridge or grant project access. A chat-only session can produce designs, code and test procedures. Editing a live place, capturing its camera and running playtests require separate tools and authorization. The optional Luau helper runs only when explicitly executed. It does not modify the place.

## No skill vs. V1 vs. V2

**Estimated first-response coverage** · No skill **14/24**, V1 **19/24**, V2 **23/24**. No model runs or playtests were performed for this comparison. V1 is available to download. V2 remains unreleased.

![Estimated checks covered across six prompts. No skill 14, V1 19, V2 23 out of 24.](docs/coverage-en.svg)

**We expect the largest difference in economy balancing.** If savings stall after an upgrade, comparing income and upkeep can expose a problem. V2 also prompts the assistant to carry the balance forward and compare purchase orders. That gives a designer a way to locate the step that stalls progression before changing a price.

**Some tasks are ties.** For a mobile results screen that keeps its pink neon, V1 already asks whether a record flash obscures the finishing time. We assigned both versions the same score for that task.

<details>
<summary>Six sample prompts, 24 checks and scoring assumptions</summary>

We assumed the same model, prompt, project context and Studio access in all three cases. The baseline has no custom skill. The scores are subjective forecasts based on what we expect a general assistant to cover and what each version explicitly guides it to consider. Each check we expect the first reply to address earns one point. A score of 3 means the first three checks in that row.

| Sample prompt | Expected checks | No skill | V1 | V2 |
| --- | --- | ---: | ---: | ---: |
| Plan a pier map without adding new systems. | 1. Preserve existing systems<br>2. Choose a safe spawn<br>3. Make the first route legible<br>4. Reserve interaction anchors | 3 | 4 | 4 |
| The truck snags despite a clear center ray. What would you check? | 1. Inspect road seams<br>2. Account for body width<br>3. Sweep the turning envelope<br>4. Check both edge paths separately | 2 | 3 | 4 |
| Distant animals are hard to see on mobile. How would you lay out the decks? | 1. Stagger targets<br>2. Reduce foreground obstructions<br>3. Check rays from both ends<br>4. Quantify portrait and landscape framing | 2 | 3 | 4 |
| Make race results readable on a small screen. Keep the pink neon. | 1. Keep the neon<br>2. Prioritize the time<br>3. Check a narrow screen<br>4. Check that the record flash leaves the time visible | 3 | 4 | 4 |
| The lift locks when a rider leaves mid-trip. How would you investigate? | 1. Reproduce the disconnect<br>2. Inspect the rider list<br>3. Verify the next call works<br>4. Separately test a delayed event from the previous ride | 2 | 3 | 3 |
| Savings stall after an upgrade. How would you diagnose the balance? | 1. Separate income and upkeep<br>2. Check net gain<br>3. Carry over the remaining balance<br>4. Compare two purchase orders tick by tick | 2 | 2 | 4 |
| **Total** | **24 equally weighted checks** | **14** | **19** | **23** |

These examples favor tasks the skill was designed for. More detailed prompts could close the gap without a skill. The scores cannot establish game quality, time saved or defect rates.

</details>

## Build and verify

Use Python 3.10 or newer from the repository root. No third-party Python packages, credentials or network calls are required.

```sh
python -m unittest discover -s tests -v
python tools/build.py
```

Outputs are `dist/roblox-game-director.zip` and `dist/studio.md`. The builder limits the ZIP to the release manifest and license. It checks the project's narrow frontmatter format, local links and reachability. The tests also exercise rebuilds and broken references. Run [the behavioral checks](tests/scenarios.md) separately. Passing packaging tests says nothing about a game's playability.

## Contributing

Include a short creator request, the observed failure, a focused change and a way to retest it. Keep optional guidance in one direct reference. Avoid private project files, third-party assets and machine-specific configuration. If you add a guide, update the manifest and link it from the skill.

An independent community project. Distributed under the [MIT License](LICENSE).
