#!/usr/bin/env python3
"""One-Star Reviews of Planet Earth — entry program.

Writes a single one-line 1-star review of Planet Earth to /output/entry.txt.
Python standard library only.
"""

import os

LINE = "One star. 4.5 billion years in and the landlord still hasn't fixed the climate, the neighbours fight over imaginary lines, and the exit fee is death."

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
