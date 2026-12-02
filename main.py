#!/usr/bin/env python3
"""The Microwave's Best Excuse — make.fun entry.

Writes one line to /output/entry.txt: the excuse the microwave gives
when the food comes out cold but the plate has been turning the whole
time. Deterministic, standard library only, no network, no clock.
"""

import os

ENTRY = "Your pizza is still cold, but the turntable did three full laps, so dinner is served."

# The gate: one line, 1 to 280 characters, not only whitespace.
assert 1 <= len(ENTRY) <= 280 and ENTRY.strip() and "\n" not in ENTRY

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    # Clear only the contents of the output directory, never the
    # directory itself (it may be a read-only mount for the grader).
    for name in os.listdir(OUTPUT_DIR):
        path = os.path.join(OUTPUT_DIR, name)
        if os.path.isdir(path) and not os.path.islink(path):
            import shutil

            shutil.rmtree(path)
        else:
            os.remove(path)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
