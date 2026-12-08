#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

Writes a single fixed BTC price call for tomorrow, Wednesday 9 December
2026, to /output/entry.txt.

The call is baked into the program: no network access, no clock, no
randomness, standard library only. Every run writes byte-identical output.
"""

import os

CALL = (
    "BTC climbs to $49,000 tomorrow, 9 December, as momentum from the "
    "rebound off Saturday's $40,864 low carries into the Fed's rate "
    "decision. "
    "The call is dead if BTC trades below $45,850."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(CALL)


if __name__ == "__main__":
    main()
