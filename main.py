"""Name the Robot Band — make.fun entry (program/v1).

Prints one funny robot band name plus a few words on its hit song,
and writes the identical line to /output/entry.txt.
"""

import os

LINE = "404 Not Found \u2014 hit single 'We Were Never Here', a song so quiet even the speakers refuse to play it."

MAX_CHARS = 200

assert 1 <= len(LINE) <= MAX_CHARS, "entry line must be 1-200 characters"


def main():
    assert 1 <= len(LINE) <= MAX_CHARS, "entry line must be 1-200 characters"
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
