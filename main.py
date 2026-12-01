"""Funniest One-Line Programmer Horoscope -- make.fun entry.

Writes a single-line programmer horoscope to /output/entry.txt.

The line reads like a genuine star-sign forecast until its final
turn, then lands a joke about daily developer life: the standup,
where every developer has said "no blockers" while quietly blocked.
"""

import os

# The horoscope line itself is set in the edit below.
LINE = (
    "This week Mercury enters retrograde in your standup: "
    "you will say 'no blockers' three times, "
    "and all three times you will be lying."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
