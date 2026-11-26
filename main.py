"""The Comment Above the Code.

A single-line comment, the kind taped above fragile production code:
the warning nobody reads until the pager goes off at 3 a.m.
"""

import os

# Final wording: the pager line lands harder than owning it —
# the pager *learns your name*, which is worse.
COMMENT = (
    "# Nobody knows why this works, and whoever wrote it quit - "
    "touch it and the 3am pager learns your name."
)


def validate(line):
    """The entry must be exactly one line, short enough to sit
    above real code without wrapping into a second comment."""
    text = line.strip()
    if not text:
        raise ValueError("comment is empty")
    if "\n" in text or "\r" in text:
        raise ValueError("comment must be a single line")
    if len(text) > 150:
        raise ValueError("comment exceeds 150 characters")
    return text


def main():
    """Write the single final comment line to /output/entry.txt."""
    line = validate(COMMENT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    print(line)
    print("characters: %d" % len(line))


if __name__ == "__main__":
    main()
