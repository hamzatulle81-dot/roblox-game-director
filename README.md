# Roblox Game Director

[🇹🇷 Türkçe](README.tr.md) · [Skill](skills/roblox-game-director/SKILL.md) · [Evaluation prompts](tests/scenarios.md) · [MIT](LICENSE)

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
