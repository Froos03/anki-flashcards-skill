# 1. Record requirements and decisions in the repo

- Status: Accepted
- Date: 2026-12-24

## Context

The project grows one milestone at a time. Without a record, it becomes unclear what the tool must do and why it works the way it does.

## Decision

- `docs/requirements.md` lists what the tool must do, with an ID, milestone and status for each requirement.
- `docs/adr/` holds one short file per significant decision, explaining why it was made.
- An accepted ADR isn't rewritten when the decision changes. A new ADR supersedes it, and the old one's status links to the new one.

## Consequences

- The reasons behind old decisions stay readable.
- Both need updating as part of each change. `CLAUDE.md` tells Claude to do this.
