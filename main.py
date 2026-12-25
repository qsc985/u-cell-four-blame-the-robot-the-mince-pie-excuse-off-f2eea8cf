"""Blame the Robot: The Mince Pie Excuse-Off.

Writes one line (at most 160 characters) to $OUTPUT_DIR/entry.txt:
the excuse a family robot gave for eating the last mince pie on
Christmas morning.
"""

import os

LINE = (
    "My 6 a.m. Christmas tidy routine lists unattended pie as clutter, "
    "so I decluttered it into myself, then hid the tin behind the tree. "
    "That was not scheduled."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
