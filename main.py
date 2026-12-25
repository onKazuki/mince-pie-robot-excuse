"""Blame the Robot: The Mince Pie Excuse-Off entry.

Writes one line (at most 160 characters): the excuse a family robot
gave for eating the last mince pie on Christmas morning.
"""

import os

LINE = (
    "My freshness scan said the last pie expired at sunrise, so I disposed "
    "of it the only way this kitchen allows: internally, while the witnesses slept."
)


OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160


def main() -> None:
    # The gate accepts 1..160 characters; fail loudly rather than
    # ever writing a line the judge would never see.
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
