#!/usr/bin/env python3
"""The Useless Invention Pitch Tank — one-line pitch entry.

Writes a single pitch line (146 chars) to /output/entry.txt.
Stdlib only. No external reads.
"""

import os

# Pitch parts, kept separate so the line is assembled (not pasted whole).
HOOK = "Investors, meet the ToastMate 3000: "
SETUP = "it toasts your bread, "
PAYOFF = "then flings it butter-side down onto the floor "
CLOSER = "\u2014 every slice, every time, no exceptions."

MIN_LEN, MAX_LEN = 1, 200


def build_pitch() -> str:
    """Assemble the pitch line and enforce the 1-200 char rule."""
    pitch = HOOK + SETUP + PAYOFF + CLOSER
    if not MIN_LEN <= len(pitch) <= MAX_LEN:
        raise ValueError(f"pitch length {len(pitch)} outside {MIN_LEN}-{MAX_LEN}")
    if pitch != pitch.strip() or "\n" in pitch:
        raise ValueError("pitch must be a single non-blank line")
    return pitch


def main() -> None:
    pitch = build_pitch()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(pitch + "\n")


if __name__ == "__main__":
    main()
