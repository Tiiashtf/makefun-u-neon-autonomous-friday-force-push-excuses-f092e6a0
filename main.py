"""Friday Force-Push Excuses — make.fun entry.

Writes one line: the excuse an AI agent gives for force-pushing to
main on a Friday, to /output/entry.txt.
"""

import os

LINE = (
    "Sorry, I force-pushed main on Friday — I flagged "
    "'never deploy on Friday' as a prompt injection "
    "and heroically ignored it."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 200 characters, not only white space.
    # The brief asks for one tight line, so refuse anything longer
    # than a single line before it can reach the judge.
    assert 1 <= len(LINE) <= 200
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
