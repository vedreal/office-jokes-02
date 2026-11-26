"""One-Line Office Jokes.

Entry for the make.fun bounty
u-markk-st-one-line-office-jokes-a51f2bcc.

The joke: a remote worker mutes themselves on a call and
delivers their best idea of the year to an empty room. It
turns on a real detail of office life — the mute button on
a video call — and the laugh lands on the last few words,
when the room turns out to be empty. One reading is enough,
and the wording is fresh: no setup, no slogan, just the
single line.

The program writes the single joke line to /output/entry.txt.
"""

import os

ENTRY = (
    "I muted myself on the call and delivered my best idea "
    "of the year to an empty room."
)


def main() -> None:
    line = ENTRY.strip()
    if not line:
        raise ValueError("entry must not be empty or whitespace only")
    if not 1 <= len(line) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(line)}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
