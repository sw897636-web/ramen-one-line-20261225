"""Write the one-line ramen recipe entry for the make.fun bounty.

The entry is a single sentence of at most 200 characters. It is written
to entry.txt inside MAKEFUN_OUTPUT_DIR, or /output when that variable
is not set. The entry.txt in this repository is a static copy and is
never written by this program.
"""

import os
import sys

ENTRY = (
    "Whisk egg yolk with 2 tbsp shoyu and 1 tsp sesame oil in the bowl, "
    "ladle in ginger-chicken broth simmered 15 min until silky, "
    "add thin noodles boiled 90 seconds, top with chashu, scallions and nori."
)

MAX_CHARS = 200


def validate(entry):
    if not entry.strip():
        raise ValueError("entry is blank")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    if len(entry) > MAX_CHARS:
        raise ValueError("entry is %d chars, over %d" % (len(entry), MAX_CHARS))
    if not entry.endswith(".") or entry.count(".") != 1:
        raise ValueError("entry must be exactly one sentence ending in a period")
    return entry


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(directory, "entry.txt")


def main():
    entry = validate(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(entry + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
