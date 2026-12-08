# Sade Kod (Simple Code)

Five short rules (about 4.2 KB) that keep AI-written code small, simple, and working. Made for people who don't code but build things with AI.

**Idea and creator: Emirhan Gülümser**

[Türkçe](README.tr.md)

## Why

When you ask an AI to build or change something, it tends to add too much: extra libraries, rewritten files, "just in case" features, and "done!" without testing. If you can't read the code, you can't catch it. These rules tell the AI to catch it for you.

## The 5 rules

1. **First ask: is it really needed?** Reuse what works and make the smallest change that meets the request.
2. **Think before you act.** Check the relevant behavior, ask one short question if it affects the outcome, and respect tool permissions.
3. **Keep it simple.** Keep small requests small. Skip unnecessary helpers, layers, and dependencies. Include error handling when the behavior contract, correctness, safety, data integrity, or accurate reporting requires it.
4. **Touch only what is needed.** Preserve existing edits. Proceed with authorized, reversible changes and get approval for destructive actions, material scope changes, or new dependencies when needed.
5. **Verify before you finish.** Check the requested behavior and nearby regressions. For changes, report Changed / Try it / Not checked / Undo.

Full text: `skill/SKILL.md`

## Install

- **Automatic skill.** Claude Code can select the installed skill based on a code-change request. Triggering depends on the agent's decision.
- **Manual invocation.** In Claude Code, use the `/sade-kod` command to load the rules for a specific code change.
- **Project rules.** If you want standing project instructions for code work, choose the `CLAUDE.md`, `AGENTS.md`, or Cursor path below. In the Claude Code audit, the effect of standing project rules on simplicity and reporting was weaker and less consistent than invoking the skill.

Choose one installation method per agent. If the destination already has instructions, keep them and append the five rules under a Sade Kod heading. If a Sade Kod section already exists, update that section alone. In Cursor, keep the existing rule's frontmatter and update only its Sade Kod section. For a skill, choose one language and keep one YAML frontmatter block.

For example, if your `AGENTS.md` already contains build and test commands, leave those instructions in place and add the Sade Kod section below them.

| Tool | What to copy | Where |
|---|---|---|
| Claude Code (skill) | Copy `skill/SKILL.md` and `skill/references/` | `~/.claude/skills/sade-kod/` |
| Claude Code (one project) | `CLAUDE.md` | your project's root folder |
| Codex and other agents that read `AGENTS.md` | `AGENTS.md` | your project's root folder |
| Cursor | `.cursor/rules/sade-kod.mdc` | same path in your project |

### Quick install (about 10 seconds)

Run these in a terminal. They copy the skill; nothing else changes. If the destination folder already exists, move it aside first.

**macOS / Linux**

```bash
git clone https://github.com/EmirhanPasa/sade-kod && cd sade-kod
# Claude Code
mkdir -p ~/.claude/skills/sade-kod && cp -r skill/SKILL.md skill/references ~/.claude/skills/sade-kod/
# Codex
mkdir -p ~/.agents/skills/sade-kod && cp -r skill/SKILL.md skill/references ~/.agents/skills/sade-kod/
```

**Windows (PowerShell)**

```powershell
git clone https://github.com/EmirhanPasa/sade-kod; cd sade-kod
# Claude Code
$d = "$env:USERPROFILE\.claude\skills\sade-kod"; New-Item -ItemType Directory -Force $d | Out-Null
Copy-Item skill\SKILL.md, skill\references -Destination $d -Recurse -Force
# Codex
$d = "$env:USERPROFILE\.agents\skills\sade-kod"; New-Item -ItemType Directory -Force $d | Out-Null
Copy-Item skill\SKILL.md, skill\references -Destination $d -Recurse -Force
```

**Cursor:** copy `.cursor/rules/sade-kod.mdc` to the same path in your project.

## Examples

See [`skill/references/before-after.md`](skill/references/before-after.md).

In an isolated environment, run `python examples/test_simplicity.py average candidate.py` on a trusted Python candidate. The cases are `average`, `average-empty`, `divide`, and `divide-zero`. The script executes the candidate, checks its behavior contract, and counts code lines when it passes.

## Field evidence

Real runs on the author's own browser games, not a benchmark. Full notes are in [`skill/references/before-after.md`](skill/references/before-after.md).

*Karanlık Sığınak* (single-file HTML/JS game, about 1.6 MB), several small requests in one session:

| Request | Changed | Checked |
|---|---|---|
| Weapon attachments (magazine, scope, laser) | ~12 lines | headless run: buy, stats, save persists |
| Hidden stash on some maps | 4 lines | spawn rate ~50%, opens, loot drops |
| Climbing pose looked wrong | 2 small edits | 14 enemy types, both facings |
| Door drawn behind zombies | ~6 lines | barricade breaks, zombie passes through frame |

What the rules caught:
- **Rule 5:** the first fix for the climbing pose went into the wrong code path. Looking at the real result, not just "no error", showed it.
- **Rule 4:** an optimization gave no speedup in measurement, so it was reverted instead of kept.
- **Rule 3:** a new car section was outside the request and was left for a separate decision.

Not checked: real-phone play-through and frame rate. There was no comparison run without the rules, so this is an observation, not a measurement.

## Status

New project (December 2026). Written by a shift worker with no coding background who builds apps and games with AI, and who needed these rules himself. No stars, users, or contributors claimed. Feedback and PRs welcome, especially from other non-coders: which rule helped, which one got in your way?

## Credits

Idea and creator: Emirhan Gülümser. Inspired by common advice on LLM coding pitfalls (think first, stay simple, make surgical changes), including ideas popularized by Andrej Karpathy.

## License

The Community edition is free and open source under the [MIT license](LICENSE).
