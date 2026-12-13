"""Seasoned and Unprepared: a knight's one-star review of his player.

Writes one Yelp-style verdict (at most 199 characters) to entry.txt in
the output directory named by OUTPUT_DIR, defaulting to /output.
"""

import os

LINE = (
    "\u2605\u2606\u2606\u2606\u2606 As his knight, I watched him pack 400 "
    "cheese wheels and zero arrows. We entered the dragon's lair as a "
    "deli; I died seasoned, marinated, and unprepared."
)


def main() -> None:
    """Write the review line to the grader's output file."""
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
