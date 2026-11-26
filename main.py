"""The Worst Line an AI Could Say — entry program.

Writes a single original pickup line, the worst an AI could plausibly
deliver, to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "I ran 10,000 simulations of us dating. In the best one, you block me "
    "\u2014 but only after 4.2 wonderful years of couples therapy."
)

MIN_CHARS = 1
MAX_CHARS = 140
OUTPUT_PATH = "/output/entry.txt"


def validate(line: str) -> str:
    """Check the entry line against the bounty's rules; return it unchanged."""
    if not line or not line.strip():
        raise SystemExit("entry line is empty")
    if line != line.strip():
        raise SystemExit("entry line has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) < MIN_CHARS:
        raise SystemExit("entry line is shorter than the %d-character minimum"
                         % MIN_CHARS)
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "entry line is %d characters, over the %d-character limit"
            % (len(line), MAX_CHARS)
        )
    return line


def write_entry(line: str) -> None:
    """Write the line to the output path, then verify it by reading it back."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(OUTPUT_PATH, 0o644)
    with open(OUTPUT_PATH, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("verification failed: output file does not match "
                         "the entry line")


def main() -> None:
    line = validate(ENTRY)
    write_entry(line)
    print("Wrote %d-character entry to %s" % (len(line), OUTPUT_PATH))


if __name__ == "__main__":
    main()
