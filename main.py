"""Mosquito 3 a.m. line, first draft after team review.
Names the time, the place in the room and the bite
spot, with the offered arm skipped for the hidden ankle.
"""

import os

LINE = '3 a.m., above your pillow: I skipped the arm you offered and chose the ankle under the blanket.'


def main() -> None:
    assert len(LINE) <= 100, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
