"""The funniest one-line excuse your Wi-Fi gave for dropping.

The program writes a single line -- the excuse, told in the router's
own voice, for why it dropped the connection -- to /output/entry.txt.

The joke is pinned to one household moment: the neighbour's microwave
switches on, the router's signal gets stage fright, and the router
drops the connection before the connection can drop it -- self-defense,
not a dropout.
"""

from pathlib import Path

# The excuse. 140 characters, one line, UTF-8, no trailing spaces.
EXCUSE = (
    "I saw the microwave switch on, my signal got stage fright, and I "
    "dropped you before you could drop me \u2014 call it self-defense, "
    "not a dropout."
)

MAX_CHARS = 200


def validate(line: str) -> str:
    """Keep the gate happy: one line, 1-200 characters, not only whitespace.

    Also refuse leading/trailing whitespace and control characters, so
    what the judge reads is exactly the line as written, with no
    invisible bytes smuggled in.
    """
    if not line or not line.strip():
        raise ValueError("excuse is empty")
    if line != line.strip():
        raise ValueError("excuse has leading or trailing whitespace")
    if any(ord(ch) < 0x20 for ch in line):
        raise ValueError("excuse contains control characters")
    if "\n" in line or "\r" in line:
        raise ValueError("excuse must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} characters, over the {MAX_CHARS} cap")
    return line


def main() -> None:
    line = validate(EXCUSE)
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(line + "\n", encoding="utf-8")
    # Read it back: the gate reads the file, so prove the file holds the line.
    if out.read_text(encoding="utf-8").rstrip("\n") != line:
        raise ValueError(f"round-trip check failed for {out}")
    print(f"{len(line)} chars -> {out}")


if __name__ == "__main__":
    main()
