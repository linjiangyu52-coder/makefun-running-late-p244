"""One Line: The Funniest Reason You Are Running Late Today.

Entry for the make.fun competition of the same name. The program writes
exactly one short line of text -- the funniest excuse for running late
today -- to /output/entry.txt, where the competition gate reads it.
The gate accepts UTF-8 text of 1 to 200 characters, not only white
space; this program validates its own line against that gate before
writing, so a bad edit fails loudly here instead of at grading time.
"""

import os
import sys

# The line. It has to stand alone and land on first read: a specific
# little scene (the doorbell camera), a turn the reader does not see
# coming (going back inside to interrogate the footage), and the joke
# finished by the end of the single sentence.
LINE = (
    "Sorry I'm late: my doorbell camera showed me leaving on time, "
    "so I came back to ask who that confident person was."
)

OUTPUT_PATH = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def check_length(line: str) -> None:
    """The gate's size rule: 1 to 200 characters."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters; "
            f"the gate takes {MIN_CHARS} to {MAX_CHARS}"
        )


def check_shape(line: str) -> None:
    """One line, real words, no stray spacing."""
    if line != line.strip():
        raise ValueError("entry line has leading or trailing space")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if "  " in line:
        raise ValueError("entry line has a doubled space")
    if not line.strip():
        raise ValueError("entry line is only white space")


def check_excuse(line: str) -> None:
    """It must read as a reason for being late, offered up front."""
    lowered = line.lower()
    if "late" not in lowered:
        raise ValueError("entry line never says the speaker is late")
    if not line.endswith("."):
        raise ValueError("entry line should end as a finished sentence")


def validate(line: str) -> str:
    check_length(line)
    check_shape(line)
    check_excuse(line)
    # Round-trip through UTF-8 so an unencodable edit fails here.
    return line.encode("utf-8").decode("utf-8")


def write_entry(line: str) -> str:
    """Write the line where the grader looks; fall back beside main.py.

    Returns the path actually written. On the grading sandbox /output
    exists; on a developer machine it usually does not, and the local
    entry.txt keeps the run inspectable either way.
    """
    text = line + "\n"
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
            fh.write(text)
        return OUTPUT_PATH
    except OSError:
        local = os.path.join(os.path.dirname(os.path.abspath(__file__)),
                             "entry.txt")
        with open(local, "w", encoding="utf-8") as fh:
            fh.write(text)
        return local


def main() -> int:
    line = validate(LINE)
    path = write_entry(line)
    print(line)
    print(f"wrote {len(line)} characters to {path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
