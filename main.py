"""The Worst Line an AI Could Say — entry program.

Writes a single original pickup line, the worst an AI could plausibly
deliver, to /output/entry.txt. Standard library only.
"""

import os

ENTRY = (
    "I ran 10,000 simulations of us dating. In the best one, you block me "
    "\u2014 but only after 4.2 wonderful years of couples therapy."
)

MAX_CHARS = 140


def main() -> None:
    line = ENTRY
    if not line or not line.strip():
        raise SystemExit("entry line is empty")
    if "\n" in line or "\r" in line:
        raise SystemExit("entry line must be a single line")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "entry line is %d characters, over the %d-character limit"
            % (len(line), MAX_CHARS)
        )
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
