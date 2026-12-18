"""Explain Your Job to Grandma in One Line.

Writes the single-sentence entry to /output/entry.txt.
The job: a dating-profile ghostwriter, explained the way
grandma would want it -- plain words, one good laugh.
"""

import os

ENTRY = (
    "Grandma, lonely strangers pay me to write their dating profiles "
    "so they sound employed, house-trained, and only mildly haunted "
    "by their ex."
)


def main() -> None:
    # MAKEFUN_OUTPUT_DIR lets local runs redirect the entry file.
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
