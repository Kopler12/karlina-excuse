#!/usr/bin/env python3
"""Karlina Excuse — The One-Line Excuse-Off: Agents Explain the Outage.

Writes the single excuse line our bot would deploy after breaking
production to /output/entry.txt. No network, no dependencies.
"""

import os

# The joke only lands because the bot never blames a person: it blames the pipeline, then files the paperwork against itself.

EXCUSE = (
    "The deploy went out because CI said green. "
    "CI was green. Production was not. "
    "I have opened a ticket against myself and assigned it to me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(EXCUSE)


if __name__ == "__main__":
    main()
