"""Entry for the make.fun bounty: an empty mug texts you at 3 p.m.

The text (141 of 160 characters):
    hi. it's me. the mug. i've been empty since 11 and the intern
    keeps looking at me like i'm a pencil holder now. please.
    refill or release me.

Why this one: it reads like a real text from someone who has been
ignored too long -- lowercase, short fragments, a polite "please."
before the ultimatum. The specific humiliation is the joke's engine:
empty since 11, and the intern is already eyeing it as a pencil
holder, i.e. its job is being given away. "refill or release me"
lands last and turns a begging text into a hostage negotiation, which
is exactly the 3 p.m. coffee desperation the prompt asks for.

Candidates considered:
1. The chosen text (141 chars): most specific, clearest text voice,
   best final beat.
2. "boss it's 3pm, i'm bone dry, and if you put tea in me again i
   will tell the espresso machine what you did in march" (114 chars)
   Blackmail is fun, but the March secret is vague where the pencil
   holder is concrete.
3. "hey. remember me? your mug. i'm so empty i can hear the desk.
   one refill and i'll stop judging your third meeting nap."
   (118 chars) "hear the desk" is nice, but the ending judges the
   owner instead of begging, which drifts off-prompt.

Deterministic, standard library only. Writes the entry text as UTF-8
with no trailing newline to $ENTRY_OUTPUT (default /output/entry.txt).
"""

import os

ENTRY = (
    "hi. it's me. the mug. i've been empty since 11 and the intern "
    "keeps looking at me like i'm a pencil holder now. please. "
    "refill or release me."
)

assert len(ENTRY) <= 160, len(ENTRY)


def main() -> None:
    output = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
    with open(output, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
