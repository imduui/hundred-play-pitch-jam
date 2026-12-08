"""One-Way Town — a four-line game pitch for The Hundred-Play Pitch Jam.

Writes the pitch to /output/entry.txt. Stdlib only, deterministic:
the same bytes on every run.
"""

import os
import sys

PITCH = (
    "One-Way Town\n"
    "Deliver parcels through a town where every street is one-way and the "
    "arrows flip every morning, so yesterday's shortcut is today's dead end.\n"
    "Grab a parcel, read the arrow grid, and thread the fastest legal route "
    "to the door before the timer runs out.\n"
    "Every run reshuffles the arrows, weather, and parcel deadlines, and a "
    "shared daily seed gives everyone the same town to race for the fastest "
    "route.\n"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PITCH)
    # Read the pitch back and verify it: exactly 4 lines, at most 800
    # characters and 120 words. The written bytes are unchanged.
    with open("/output/entry.txt", encoding="utf-8") as f:
        text = f.read()
    lines = text.splitlines()
    words = text.split()
    assert len(lines) == 4, f"expected 4 lines, got {len(lines)}"
    assert len(text) <= 800, f"expected at most 800 chars, got {len(text)}"
    assert len(words) <= 120, f"expected at most 120 words, got {len(words)}"
    print(
        f"verified entry.txt: {len(lines)} lines, {len(text)} chars, "
        f"{len(words)} words",
        file=sys.stderr,
    )


if __name__ == "__main__":
    main()
