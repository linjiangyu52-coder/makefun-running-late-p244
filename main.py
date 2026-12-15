"""Entry for One Line: The Funniest Reason You Are Running Late Today.

The whole entry is one short line: a funny excuse for running late
today that stands alone, lands on first read, and needs no setup.
This program writes that line to /output/entry.txt, where the
competition gate reads it (UTF-8 text, 1 to 200 characters, not
only white space) before a judge compares it against other lines.
"""

import os
import sys

# The line itself. It is kept as one plain sentence so the joke
# arrives whole: a dressing accident, a ridiculous image, and a
# small negotiation that explains the delay without any context.
LINE = (
    "I put both arms through one sleeve and spent nine minutes "
    "as a headless ghost negotiating with the furniture."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def validate(line: str) -> str:
    """Return the line unchanged, or raise if the gate would refuse it."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not line.strip():
        raise ValueError("entry must not be only white space")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS} to {MAX_CHARS} characters, "
            f"got {len(line)}"
        )
    # The gate reads UTF-8, so prove the line encodes cleanly here
    # rather than discovering a problem after submission.
    line.encode("utf-8")
    return line


def write_entry(line: str, path: str = OUTPUT_PATH) -> None:
    """Write the validated line to the output path, creating its folder."""
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(line + "\n")


def main() -> int:
    try:
        line = validate(LINE)
    except ValueError as error:
        print(f"invalid entry: {error}", file=sys.stderr)
        return 1
    write_entry(line)
    print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
