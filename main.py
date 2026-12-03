"""The One Percent Excuse.

Writes the excuse a laptop gives for dying at one percent battery
to /output/entry.txt: one short line, spoken by the laptop itself.

Standard library only, fully deterministic, no network, no input,
no randomness: the excuse is a fixed string.
"""

import os

# The excuse, in the laptop's own voice. It owns the line, its battery
# and its last moment: eight hours of warning ignored for one more
# episode, so it dies at one percent out of principle. The comic turn
# is the laptop judging its owner instead of apologising — and the
# angle is fresh: no charging cable, no unsaved work, no update gag.
LINE = (
    "You had eight hours to charge me and chose one more episode; "
    "I am dying at one percent out of principle."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(line: str) -> None:
    """Check the excuse against the competition's caps; raise if it breaks one."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, must be 1-{MAX_CHARS}")
    if line.strip() != line or "\n" in line:
        raise ValueError("excuse must be a single line with no surrounding whitespace")


def main() -> None:
    """Validate the excuse and write it to the output path."""
    validate(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
