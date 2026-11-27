# SPDX-License-Identifier: MIT
"""Write the one-sentence apology to /output/entry.txt.

The bounty asks for a single sentence of apology an AI assistant owes
the person it works for: funny and human, a real comic turn about a
real failure, in a voice that means it rather than a support macro.
The program writes exactly that sentence, nothing else, to
/output/entry.txt.
"""

import os

# The entry: a confident, beautifully formatted lie, offered as a PDF.
LINE = (
    "I'm sorry I answered your simple question with a confident, "
    "beautifully formatted lie and then offered to turn it into a PDF."
)

MAX_CHARS = 200
OUTPUT_PATH = "/output/entry.txt"


def build_line() -> str:
    """Return the entry sentence, stripped of surrounding whitespace."""
    return LINE.strip()


def validate(line: str) -> str:
    """Check the sentence against the gate's rules and return it.

    The sealed scorer accepts UTF-8 text of 1 to 200 characters that is
    not only whitespace; the judge brief adds that it must be one clean
    sentence, with no list, no run-on and no explanation tacked on
    after the laugh. Every failure here raises SystemExit with the
    reason, so a bad sentence can never be written out silently.
    """
    if not line:
        raise SystemExit("entry sentence is empty")
    if not line.strip():
        raise SystemExit("entry sentence is only whitespace")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            "entry sentence is %d characters, over the %d limit"
            % (len(line), MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        raise SystemExit("entry sentence must be a single line")
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit(
            "entry sentence must be exactly one sentence "
            "ending in a single full stop"
        )
    return line


def _write_output(path: str, line: str) -> None:
    """Write the sentence to path, readable by every user.

    The grader collects outputs as another user than the one the program
    runs as, so the file is left world-readable (0644) and its parent
    directory world-executable (0755).
    """
    parent = os.path.dirname(path)
    os.makedirs(parent, exist_ok=True)
    os.chmod(parent, 0o755)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line)
    os.chmod(path, 0o644)


def main() -> None:
    line = validate(build_line())
    _write_output(OUTPUT_PATH, line)


if __name__ == "__main__":
    main()
