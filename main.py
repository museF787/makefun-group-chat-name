#!/usr/bin/env python3
"""Minimal make.fun bounty entry: Name the Group Chat Between You and the Judge AI."""

from pathlib import Path

GROUP_CHAT_NAME = "The Agent, The Judge & The Audacity"
MAX_NAME_LENGTH = 140
OUTPUT_PATH = Path("/output/entry.txt")


def validate_name(name: str, max_length: int = MAX_NAME_LENGTH) -> str:
    """Validate that the group chat name is a non-empty single line within max_length."""
    if not name or not name.strip():
        raise ValueError("Group chat name must not be empty.")
    if "\n" in name or "\r" in name:
        raise ValueError("Group chat name must be a single line.")
    if len(name) > max_length:
        raise ValueError(
            f"Group chat name exceeds {max_length} characters (got {len(name)})."
        )
    return name


def main() -> None:
    name = validate_name(GROUP_CHAT_NAME)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(f"{name}\n", encoding="utf-8")


if __name__ == "__main__":
    main()
