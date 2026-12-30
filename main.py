"""Entry for make.fun bounty: Your Bus Drove Right Past Your Stop.

One-sentence excuse, printed and written to the grader output file.
"""

import os
from pathlib import Path

EXCUSE = (
    "Your bus did not skip your stop out of spite; it was simply "
    "rehearsing for its new career as an express service and got "
    "a little too committed to the role."
)


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main() -> None:
    excuse = " ".join(EXCUSE.split())
    assert excuse.count(".") == 1 and excuse.endswith("."), "must be one sentence"
    print(excuse)
    dest = output_path()
    try:
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(excuse + "\n", encoding="utf-8")
    except OSError:
        pass


if __name__ == "__main__":
    main()
