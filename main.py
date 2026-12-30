"""One-sentence excuse, spoken by the bus itself.

Prints the sentence and writes it to entry.txt in the grader output dir.
"""

import os
from pathlib import Path

SENTENCE = (
    "I did see you sprinting in my side mirror, one shoe untied, but with forty passengers "
    "aboard, the light turning green, and a timetable that docks me "
    "for every late minute, stopping would have meant explaining "
    "myself to everyone already on board."
)


def main() -> None:
    print(SENTENCE)
    # Grader reads entry.txt from $MAKEFUN_OUTPUT_DIR, or /output by default.
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        (out_dir / "entry.txt").write_text(SENTENCE + "\n", encoding="utf-8")
    except OSError:
        pass  # stdout still carries the sentence if the dir is unwritable


if __name__ == "__main__":
    main()
