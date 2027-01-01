# Roblox Game Director

**A free Roblox design skill for Claude Code, Claude, Codex and Roblox Studio Assistant.** Research a reference, plan an original level and check it from the player's camera.

[![Studio map study with foxes, deer and a panda on staggered terraces](docs/grove.jpg)](https://hamzatulle81-dot.github.io/roblox-game-director/)

[**Try the interactive demo**](https://hamzatulle81-dot.github.io/roblox-game-director/#demo) · [Watch the 17-second video](https://hamzatulle81-dot.github.io/roblox-game-director/) · [Download V4](https://github.com/hamzatulle81-dot/roblox-game-director/releases/latest/download/roblox-game-director.zip) · [MIT](LICENSE)

## Can you spot the panda?

> My wildlife map looks great from above. On mobile, distant animals disappear. Keep my neon signs and current controls. Map only.

Start with the player camera. Trace the whole crossing from both ends of the deck, including the part behind the controls. If a label cuts across the animal, move the sign toward the return route. Keep the neon and the controls intact.

[![Closer Studio view of a panda crossing the path](docs/panda.jpg)](https://hamzatulle81-dot.github.io/roblox-game-director/#demo)

These are Studio captures of a map prototype. The [interactive example](https://hamzatulle81-dot.github.io/roblox-game-director/#demo) adds a mock control to show the effect of moving a button when interface changes are allowed. The separate [screen study](https://hamzatulle81-dot.github.io/roblox-game-director/study.html) uses simulated dimensions. In its landscape example, a centered button covers 4,800 square pixels of the crossing. Moving the control to the edge clears it. Verify real input and text on a device.

## Install

With the [skills CLI](https://www.skills.sh/docs/faq), run

```sh
npx skills add hamzatulle81-dot/roblox-game-director
```

Or choose your host below. Keep the skill folder intact and back up any customizations before updating.

| Host | Setup | Try it |
| --- | --- | --- |
| Claude Code | Copy [the folder](skills/roblox-game-director) to `~/.claude/skills/` or your project's `.claude/skills/` | `/roblox-game-director Review the first turn of my race map.` |
| Codex | Copy the same folder into `~/.codex/skills/` or the project's `.agents/skills/` | `$roblox-game-director Check my menu on a narrow screen.` |
| Claude with skill uploads | Import the [single-folder ZIP](https://github.com/hamzatulle81-dot/roblox-game-director/releases/latest/download/roblox-game-director.zip) | Ask Claude to use Roblox Game Director |
| Studio Assistant | Create a personal skill with the name and description from [SKILL.md](skills/roblox-game-director/SKILL.md) and the [Studio body](https://github.com/hamzatulle81-dot/roblox-game-director/releases/latest/download/studio.md) | Ask for `roblox-game-director` |

Start a fresh session if needed. GitHub’s source ZIP contains development files. The skill grants no Studio access. Research, place editing and playtests depend on available tools and permissions.

## What changed in V4

- [Research the right reference](skills/roblox-game-director/references/research.md) and [read actual gameplay frames](skills/roblox-game-director/references/frames.md). Separate observable facts from design choices.
- [Connect art and interface](skills/roblox-game-director/references/visual-language.md), [trace interaction states](skills/roblox-game-director/references/interaction-flow.md) and [preserve choices across revisions](skills/roblox-game-director/references/continuity.md).
- [Compare HUD candidates](skills/roblox-game-director/references/screen-study.md) with an offline Python checker. Try the [worked lookout example](docs/lookout.md).

![Guide, genre and Luau tool counts across four versions](docs/coverage-en.svg)

[V1](https://github.com/hamzatulle81-dot/roblox-game-director/releases/tag/v1.0.1) · [V2](https://github.com/hamzatulle81-dot/roblox-game-director/releases/tag/v2.0.0) · [V3](https://github.com/hamzatulle81-dot/roblox-game-director/releases/tag/v3.0.0) · [V4](https://github.com/hamzatulle81-dot/roblox-game-director/releases/tag/v4.0.0) · [Historical no-skill comparison and assumptions](docs/forecast.md)

## Run the checks

Use Python 3.10+ at the repository root. No external packages are required.

```sh
python -m unittest discover -s tests -v
python tools/build.py
python skills/roblox-game-director/scripts/screen_study.py skills/roblox-game-director/assets/marsh.json --html study.html
```

The builder produces the ZIP, Studio text and optional [DirectorTools model](https://github.com/hamzatulle81-dot/roblox-game-director/releases/latest/download/DirectorTools.rbxmx) in `dist/`. Import the model into ServerStorage in an isolated test place. Its ten ModuleScripts run only when called. Read the [measurement guide](skills/roblox-game-director/references/measure.md), [advanced examples](skills/roblox-game-director/references/lab.md) and [validation limits](tests/validation.md).

## Share a case

[Open an issue](https://github.com/hamzatulle81-dot/roblox-game-director/issues/new) with the prompt, host, device, expected result and what happened. Remove private project data. Contributions are welcome with a reproducible [test scenario](tests/scenarios.md).

[Community launch kit](docs/share.md) · Independent community project · [MIT license](LICENSE)
