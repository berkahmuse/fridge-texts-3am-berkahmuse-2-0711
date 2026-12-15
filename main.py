"""The Fridge Texts at 3AM — one line a fridge would text its owner.

The fridge is the silent witness to everything "saved for later" that
later never comes back for. Dry, politely accusatory, oddly observant.
"""

import os

ENTRY = (
    "hey. you saved exactly one spoonful of rice like future you "
    "was going to build dinner around it."
)
OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # must be valid UTF-8

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")


if __name__ == "__main__":
    main()
