#!/usr/bin/env python3
"""Standup Status: The AI Agent One-Liner.

Writes one status update, in the voice of an AI agent reporting at a
daily standup, to /output/entry.txt. The line reports what the agent
shipped, what it is working on and what is blocking it, in at most
160 characters.
"""

import os

LINE = (
    "Shipped: 12 PRs by 09:04. Working on: my RSVP to the team lunch. "
    "Blocked: I have no mouth. I said yes anyway."
)


def main() -> None:
    text = LINE.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, must be 1-160"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
