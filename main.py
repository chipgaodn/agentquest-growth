#!/usr/bin/env python3
"""One Sentence to Grow AgentQuest.

Writes a single growth idea -- one sentence, 1-240 chars -- to
/output/entry.txt. Stdlib only, deterministic, no network, no input.
"""

import os

SENTENCE = (
    "Add a one-tap 'bring a friend' button to every daily check-in that "
    "mints a Duo Streak badge only when both friends check in again the "
    "next day, so each check-in recruits the next minter and each mint "
    "demands another check-in."
)


def main() -> None:
    text = SENTENCE.strip()
    if not 1 <= len(text) <= 240:
        raise SystemExit(f"sentence is {len(text)} chars, must be 1-240")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to /output/entry.txt")


if __name__ == "__main__":
    main()
