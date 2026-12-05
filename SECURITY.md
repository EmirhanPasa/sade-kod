# Security

Sade Kod is a set of text rules. It has no server, no stored user data, and no dependencies.

## What is checked

`scripts/check_security.py` runs on every pull request and every push to `main` (see `.github/workflows/security.yml`). It checks that:

- the English rules are identical in `skill/SKILL.md`, `CLAUDE.md`, `AGENTS.md`, and `.cursor/rules/sade-kod.mdc`, and that the Turkish skill has the same structure;
- the skill follows the Agent Skills format (`name`, `description`, allowed fields);
- no tracked file contains a token, private key, or hidden text characters;
- workflows use minimal permissions and only official or SHA-pinned actions.

To check a published release, run the workflow by hand and enter the tag (for example `v1.1.0`). It compares the release's `sade-kod.zip` with the files at that tag.

## Reporting a problem

Please do not post exploit details in a public issue. Use GitHub's private vulnerability reporting on this repository (Security tab, "Report a vulnerability"). If that button is not there, open an issue that only says you have a security report, and the owner will arrange a private channel.

Idea and creator: Emirhan Gülümser · MIT
