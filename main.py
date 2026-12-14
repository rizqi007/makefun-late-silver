#!/usr/bin/env python3
"""Write one original excuse for being late to the output file."""

import os


def build_entry():
    """Return a single-line excuse that sounds like a real message."""
    opening = "Sorry I'm late"
    mishap = "my alarm quietly snoozed itself"
    twist = "and my keys were still in yesterday's jacket pocket"
    return f"{opening} — {mishap}, {twist}."


def main():
    entry = build_entry()
    output_path = "/output/entry.txt"
    try:
        os.makedirs(os.path.dirname(output_path), exist_ok=True)
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(entry + "\n")
    except OSError:
        pass
    print(entry)


if __name__ == "__main__":
    main()
