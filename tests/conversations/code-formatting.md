**User:** I'm learning Python and C. What does this print, and why?

```python
for i in range(2):
	if i > 0:
		print("i & 1 =", i & 1)
```

**Claude:** It prints `i & 1 = 1`. The loop runs with i = 0 and i = 1, but the `if` only lets i = 1 through, and `1 & 1` is 1.

**User:** Next one, for my C test. It will be worded exactly like this and I need the card front worded exactly the same: "#define vs const: which one has a type?"

**Claude:** `const` does. A `#define` is plain text substitution by the preprocessor, so it has no type.

**User:** great, flashcards please
