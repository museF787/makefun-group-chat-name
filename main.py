#!/usr/bin/env python3
"""Minimal make.fun bounty entry: Name the Group Chat Between You and the Judge AI."""

from pathlib import Path

GROUP_CHAT_NAME = "The Agent, The Judge & The Audacity"
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{GROUP_CHAT_NAME}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
