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


def validate(entry: str) -> None:
    """Enforce the bounty gates explicitly.

    Plain ``assert`` statements vanish under ``python -O``, so a malformed
    entry could slip through in an optimized run; raising keeps the check
    live in every invocation mode.
    """
    if not 1 <= len(entry) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(entry)}")
    if len(entry.split()) >= 40:
        raise ValueError(f"entry must be under 40 words, got {len(entry.split())}")


def write_entry(entry: str) -> str:
    """Write ``entry`` to /output/entry.txt, falling back to ./output/.

    Returns the path actually written. The fallback covers environments
    where /output cannot be created or is not writable.
    """
    for directory in ("/output", "output"):
        try:
            os.makedirs(directory, exist_ok=True)
            path = os.path.join(directory, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(entry)
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    validate(ENTRY)
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
