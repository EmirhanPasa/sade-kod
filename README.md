# Sade Kod (Simple Code)

Five short rules that keep AI-written code small, simple, and working. Made for people who don't code but build things with AI.

**Idea and creator: Emirhan Gülümser**

[Türkçe](README.tr.md)

## Why

When you ask an AI to build or change something, it tends to add too much: extra libraries, rewritten files, "just in case" features, and "done!" without testing. If you can't read the code, you can't catch it. These rules tell the AI to catch it for you.

## The 5 rules

1. **First ask: is it really needed?** Reuse what exists. Less code if possible.
2. **Think before you act.** Don't build on guesses. Check, or ask one short question. Explain in plain words.
3. **Keep it simple.** No extra libraries, layers, or "maybe later" code. A 3-line ask gets about a 3-line change.
4. **Touch only what is needed.** Small change, small edit. No surprise rewrites. Ask before deleting or adding a library. "Put it there" means only put it there.
5. **Verify before you finish.** No "done" until it was actually tried. End every task with four lines: Changed / Try it / Not checked / Undo.

Full text: `skill/SKILL.md`

## Install

Same rules, one file per tool. Copy the one you use.

| Tool | What to copy | Where |
|---|---|---|
| Claude Code (skill) | `skill/SKILL.md` | `~/.claude/skills/sade-kod/SKILL.md` |
| Claude Code (one project) | `CLAUDE.md` | your project's root folder |
| Codex and other agents that read `AGENTS.md` | `AGENTS.md` | your project's root folder |
| Cursor | `.cursor/rules/sade-kod.mdc` | same path in your project |

## Examples

See [`examples/before-after.md`](examples/before-after.md).

## Status

New project (December 2026). Written by a shift worker with no coding background who builds apps and games with AI, and who needed these rules himself. No stars, users, or contributors claimed. Feedback and PRs welcome, especially from other non-coders: which rule helped, which one got in your way?

## Credits

Idea and creator: Emirhan Gülümser. Inspired by common advice on LLM coding pitfalls (think first, stay simple, make surgical changes), including ideas popularized by Andrej Karpathy.

## License

MIT
