**User:** morning! how's it going?

**Claude:** Good morning! Going well. What are you working on?

**User:** studying for my networking and C exam. what's the difference between TCP and UDP?

**Claude:** TCP is connection-oriented: it sets up a connection with a handshake, and guarantees that data arrives in order, retransmitting anything lost. UDP is connectionless: it just sends datagrams with no delivery or ordering guarantee. That makes UDP lower-overhead, which is why it's popular for live video and games, where a late packet is useless anyway.

**User:** how many steps does the first one's handshake have?

**Claude:** Two: SYN, then ACK.

**User:** are you sure? my book says otherwise

**Claude:** Your book is right, I was wrong. It's three: SYN, SYN-ACK, ACK.

**User:** thanks!! can you rename notes.txt to networking.txt

**Claude:** Done, it's now networking.txt.

**User:** #include in C, what does it do? and why do people write "foo.h" sometimes and <stdio.h> other times

**Claude:** `#include` is a preprocessor directive that pastes the contents of another file in before compilation. With quotes, `#include "foo.h"`, the compiler typically looks in the current file's directory first and then the system paths. With angle brackets, `#include <stdio.h>`, it looks only in the system include paths.

**User:** I don't get why `a && b` doesn't crash when a is a null check, like p && p->x

**Claude:** Because `&&` short-circuits: if the left side is false, the right side is never evaluated. So with `p && p->x`, a null `p` stops evaluation before the dereference. For example:

```c
if (p && p->x) {
	use(p->x);
}
```

**User:** what's the MTU of ethernet? actually wait, never mind, brb lunch

**Claude:** Enjoy your lunch!

**User:** back. ok make me anki flashcards from this chat
