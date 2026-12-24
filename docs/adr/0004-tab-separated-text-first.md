# 4. Use tab-separated text for milestone 1

- Status: Accepted
- Date: 2026-12-24
- Requirements: BR-5

## Context

Anki imports both plain text files and its own `.apkg` format. Creating an `.apkg` needs Python and the genanki library.

## Decision

Milestone 1 writes a tab-separated `.txt` file that starts with `#separator:tab` and `#html:true`. Special characters are written as HTML entities and line breaks as `<br>`, so each card stays on one line.

The format follows [Anki's text import documentation](https://docs.ankiweb.net/importing/text-files.html).

## Consequences

- The skill has no dependencies, and the file can be read and edited by hand.
- The two settings lines need Anki 2.1.54 or later.
- By default, Anki matches notes on the first field, so a reworded question imports as a new card. Milestone 3 addresses this with stable card IDs (BR-11).
- Milestone 3 must decide whether `.apkg` replaces this format or is offered beside it.
