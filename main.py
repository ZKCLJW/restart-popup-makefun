"""Restart Required to Update: The Honest One-Line Popup.

Writes the single honest popup line to /output/entry.txt.
"""

import os

LINE = (
    "Restart required to install updates — yes, now, mid-sentence, "
    "40 unsaved tabs and all. 'Remind me tomorrow' is decorative; "
    "the countdown is not, and it won't wait for you to finish that email."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
