#!/usr/bin/env python3
"""Write the one-line phone-at-1% excuse entry."""

from pathlib import Path

ENTRY = (
    "I'm taking your 2 a.m. texts with me \u2014 plug me in, or explain "
    "to your ex why the evidence died at 1%."
)


def validate(entry: str) -> None:
    if not 1 <= len(entry) <= 140:
        raise ValueError(f"entry must be 1-140 characters, got {len(entry)}")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if entry != entry.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    if len(entry) >= 2 and entry[0] == entry[-1] and entry[0] in "\"'":
        raise ValueError("entry must not be wrapped in quotes")


def main() -> None:
    validate(ENTRY)
    # Judge path first, then local fallbacks for testing outside the
    # judging container where /output may not be writable.
    candidates = [
        Path("/output/entry.txt"),
        Path("./output/entry.txt"),
        Path("./entry.txt"),
    ]
    last_error = None
    for target in candidates:
        try:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(ENTRY + "\n", encoding="utf-8")
            print(f"wrote {len(ENTRY)} characters to {target}")
            return
        except OSError as exc:
            last_error = exc
    raise SystemExit(f"could not write entry: {last_error}")


if __name__ == "__main__":
    main()
