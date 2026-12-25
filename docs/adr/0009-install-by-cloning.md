# 9. Install by cloning the repository into the skills folder

- Status: Accepted
- Date: 2026-12-26
- Requirements: BR-12

## Context

Someone new needs a short way to install the skill, and a way to get later versions. Claude Code loads personal skills from `~/.claude/skills/<name>/SKILL.md`, and this repository has `SKILL.md` at its root.

## Decision

The README tells people to clone the repository to `~/.claude/skills/anki-flashcards`. For the Claude app, it gives a command that packs only `SKILL.md` into a ZIP file to upload.

We considered publishing a Claude Code plugin (installs from inside Claude Code, but adds files and a structure to maintain for a single skill) and copying `SKILL.md` by hand (needs no Git, but gives no easy way to update).

## Consequences

- Installing and updating take one command each.
- Users need Git and access to the repository.
- The tests and records are downloaded too. The skill doesn't use them.
- `SKILL.md` must stay at the root of the repository.
- The Claude app doesn't update by itself. Each new version must be uploaded again.
