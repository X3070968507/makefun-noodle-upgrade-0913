#!/usr/bin/env python3
"""Write the one-sentence entry to /output/entry.txt."""

import os
from pathlib import Path

SENTENCE = (
    "Temper an egg yolk whisked with Kewpie mayo, garlic and chili crisp "
    "by streaming in steaming broth, stirring, for a glossy, silky, "
    "garlicky, fiery soup clinging to each noodle."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(SENTENCE + "\n", encoding="utf-8")
    except OSError:
        # Local fallback when /output is not writable.
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(SENTENCE + "\n", encoding="utf-8")
        print(f"Wrote entry to {fallback} (could not write {output})")
    else:
        print(f"Wrote entry to {output}")


if __name__ == "__main__":
    main()
