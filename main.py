"""Write the cold-email subject-line formula entry to /output/entry.txt.

One reusable fill-in formula plus one filled example, 21 words / 141 chars:
under the 40-word brief and inside the 1-280 character gate. The slots force
specificity (a named person, their company, a recent trigger, a small number
of fixes, a costly pain) and the example fills every slot exactly as written.
Deterministic, Python standard library only, no model call.
"""
import os

ENTRY = (
    "Formula: [Name], [Company] [recent trigger]: [number] fixes for [costly pain]?\n"
    "Example: Maya, Loopwork hiring 12 reps: 3 fixes for ramp time?"
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280
    assert len(ENTRY.split()) < 40
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
