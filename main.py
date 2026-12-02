# SPDX-License-Identifier: MIT
"""Sell Ice to a Penguin entry.

Writes one line that sells ice to a penguin to /output/entry.txt.
The line stays within the 199-character gate and never changes
between runs, so two executions produce identical output.
"""

import os

LINE = (
    "Penguin, your whole neighborhood is ice — but none of it is artisanal, "
    "single-origin, or shaped like a tiny penguin. This one is all three."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, "entry line out of gate range"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
