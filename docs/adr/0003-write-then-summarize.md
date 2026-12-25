# 3. Write the deck first, then summarize it

- Status: Accepted
- Date: 2026-12-24
- Requirements: BR-6

## Context

The user could approve the cards before the file is written, or see them afterwards.

## Decision

Write the file immediately, then list the cards and what was skipped. The user can then ask for changes.

## Consequences

- Making a deck takes one step.
- A bad card can reach the file, so the user should read the summary before importing.
- Existing files are never overwritten, so a second attempt creates a second file.
