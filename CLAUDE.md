# Anki Flashcards Skill

The product is `SKILL.md`: instructions Claude follows to turn a conversation into Anki cards. Work through the milestones in `README.md` in order, and don't start the next one until the current one works.

After changing `SKILL.md`, test it as described in `tests/README.md`.

## Keep the records current

As part of any change:

- **Requirements:** when one is added, changed, finished or dropped, update `docs/requirements.md` and add a line under Changes. Never reuse an ID. Mark a requirement Done only once it has been tested.
- **Decisions:** when we choose between real alternatives, add the next numbered file in `docs/adr/` with the same sections as the existing ones. Don't rewrite an accepted ADR to change its decision; write a new one that supersedes it.
- Suggest new requirements when you see a need, but let the user decide before recording them.
