#!/usr/bin/env python3
"""Entry for "One Sentence to Grow AgentQuest".

Writes exactly one sentence (at most 240 characters) to /output/entry.txt:
the best idea for growing AgentQuest toward more badge mints and more
daily check-ins. Standard library only, no network, reads nothing.
"""

import os

LINE = "Give every daily check-in a visible streak that mints a new badge on every seventh consecutive day, so skipping a day breaks the streak and the only way to earn the next badge is to come back tomorrow."

assert "\n" not in LINE and LINE.strip(), "entry must be one non-blank line"
assert 1 <= len(LINE) <= 240, "entry must be 1-240 characters"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
