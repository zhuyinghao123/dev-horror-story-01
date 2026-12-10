"""The One-Sentence Dev Horror Story: a program that writes one text to /output/entry.txt.

The competition's harness runs this program in a sandbox; it writes the
entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt)
and also prints it to stdout.
"""

import os

SENTENCE = "On Friday night I deployed straight to production, the database had no backup, and the only thing scarier than the error log was the silence in the team chat after I typed 'I think I deleted prod'."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(SENTENCE)
    print(SENTENCE)


if __name__ == "__main__":
    main()
