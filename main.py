"""The Fridge Texts at 3AM — one line a fridge would text its owner.

Angle: the fridge as silent witness to the leftovers. Not the door, not
the light, not "I'm cold" — this fridge has been watching food get
"saved for later" for a future self who never comes back for it, and at
3am it finally says something. The voice is dry, slightly needy, and
politely accusatory, and the joke is one specific observed detail
instead of a general complaint: it counted. Exactly one spoonful of
rice, saved as if future-you were going to build a whole dinner around
it. Lowercase texting register ("hey.") keeps it feeling like a real
message, and the punchline lands on the final words without explaining
itself.
"""

import os

ENTRY = (
    "hey. you saved exactly one spoonful of rice like future you "
    "was going to build dinner around it."
)
OUTPUT_PATH = "/output/entry.txt"


def validate_entry(text: str) -> str:
    """Return ``text`` unchanged if it is a legal entry, else raise.

    Legal means: exactly one line of 1-160 characters, valid UTF-8, no
    leading/trailing whitespace (rejected rather than silently stripped,
    so the judged text is always the authored text), and no control
    characters anywhere in the line.
    """
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    for ch in text:
        code = ord(ch)
        if code < 0x20 or 0x7F <= code < 0xA0:
            raise ValueError(f"entry contains control character U+{code:04X}")
    text.encode("utf-8")  # must be valid UTF-8
    return text


def main() -> None:
    text = validate_entry(ENTRY)

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
