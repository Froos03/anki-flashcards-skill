---
name: anki-flashcards
description: Turn the questions and answers in the current conversation into a flashcard file that Anki can import. Use when the user asks to make flashcards, Anki cards, a deck or study cards from this chat, or wants to save what they learned here for spaced repetition.
---

# Anki Flashcards

Scan the current conversation, turn its genuine question-and-answer exchanges into flashcards, and save them as a tab-separated text file for Anki. Write the file straight away without asking for approval, then summarize it so the user can ask for changes.

If the user limits the scope ("only the part about TCP"), use only that part.

## 1. Select the exchanges

Go through the whole conversation from the beginning, not only the latest messages.

Include an exchange when the user asked about a concept, fact, reason, process or distinction, and the conversation explained it. The question can be implied: "I don't get why X" counts.

Skip:

- small talk, thanks and other filler, even when phrased as a question ("do you like biology?")
- advice about the user's own situation ("should I revise tonight?")
- requests to do something ("fix this file", "write an email"), unless a concept was also explained; then use only the explanation
- questions that were never answered
- details that matter only to this conversation, such as file paths, plans or the user's personal details
- messages about making the flashcards

If an answer was corrected later in the conversation, use the corrected version only.

## 2. Write the cards

- **Make the question stand alone.** Someone who never saw the conversation must understand it. Replace "it", "that" and "the second one" with what they refer to.
- **Test one idea per card.** If an exchange explains several separate ideas worth remembering, write a card for each.
- **Condense the answer** to its key point, usually one or two sentences. Keep any condition or exception that the answer would be wrong without.
- **Keep code only when the card needs it**, such as when the question is about the code itself. Trim it to the lines that matter.
- **Add nothing new.** Use only what the conversation says, even if you know more. If you think an answer in it is wrong, keep it out of the deck and say so in the summary.
- **Keep the language** the user asked the question in.

## 3. Merge repeats

Compare every card with the others by meaning, not wording. Two cards are repeats if they test the same knowledge, so that anyone who can answer one can answer the other. This often happens when the user asks again later, asks for a reminder or checks their understanding ("so X is basically Y, right?").

Keep one card for each group of repeats. Use the clearest question, and combine the useful details from the answers as long as the card still covers one idea.

Cards on the same topic that test different things are not repeats. "What is osmosis?" and "How does osmosis differ from diffusion?" are two cards.

## 4. Flag uncertain answers

Start the answer with `⚠ Unverified: ` when the conversation left its correctness in doubt:

- the answer was given as a guess or with doubt ("I think", "I'm not certain", "you should check this")
- the user or a source disagreed with it, and that was never settled; give both versions without naming people ("Prophase or prometaphase; not settled")

Don't flag an answer when:

- the doubt was settled later in the conversation
- words like "usually" or "most" are part of the fact itself ("most enzymes are proteins")

Translate "Unverified" into the card's language. The flag reflects doubt in the conversation only; section 2 covers answers that you think are wrong.

## 5. Format the file

Write UTF-8 text. The first two lines are import settings for Anki:

```
#separator:tab
#html:true
```

After them, write one card per line: the question, one tab character, the answer. Use a real tab, not spaces or the characters `\t`. Add no column titles, numbering or blank lines.

Inside the question and answer, in this order:

1. Replace `&` with `&amp;`, `<` with `&lt;`, `>` with `&gt;` and `"` with `&quot;`.
2. Replace each tab with four spaces, and each line break with `<br>`. In code, write each indenting space as `&nbsp;`, including those that replaced a tab, because Anki collapses ordinary ones.
3. If the question starts with `#`, write that character as `&#35;`. Otherwise Anki ignores the line as a comment.

Use no Markdown, because Anki shows it as plain symbols.

Write mathematical formulas as LaTeX between `\(` and `\)`, which Anki displays as proper maths: `\(x^2\)`, not `$x^2$`, `x^2` or `x²`. Use `\[` and `\]` for a formula that needs its own line. The replacements above apply inside formulas too, so `<` is still `&lt;`. Ordinary numbers, dates, prices and percentages are not formulas.

## 6. Save the file

Save it in the current folder as `anki-<topic>-<YYYY-MM-DD>.txt`, where `<topic>` is one to three lowercase words joined by hyphens, covering the main subjects. If that name is taken, add `-2`, `-3` and so on. Never overwrite an existing file.

If you can't write files here, give the full contents in a code block and tell the user to save it as a `.txt` file.

If no exchange qualifies, write no file and say why.

## 7. Summarize

Tell the user:

- where the file is and how many cards it has
- the cards, as a readable list without the HTML codes
- what you skipped, in a line or two, and any answer where you used a later correction
- which questions you merged as repeats, if any
- which cards are flagged ⚠ and why, if any, with a suggestion to check them before studying
- how to import it: in Anki, choose **File > Import**, select the file, check that the first field maps to Front and the second to Back, then import (needs Anki 2.1.54 or later)

## Example

Conversation:

> **User:** hey, hope you're well!
> **User:** what does the `<br>` tag do in HTML?
> **Claude:** It inserts a line break. It's a void element, so it has no closing tag.
> **User:** cool. rename my file to index.html

File contents, with a real tab between question and answer:

```
#separator:tab
#html:true
What does the &lt;br&gt; tag do in HTML?	It inserts a line break.
Why does the HTML &lt;br&gt; tag have no closing tag?	It is a void element.
```

The greeting and the rename request are skipped. The answer holds two ideas, so it becomes two cards.
