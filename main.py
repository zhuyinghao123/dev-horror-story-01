"""Write the one-sentence dev horror story to the harness output file."""

import os
import sys


def story() -> str:
    # One sentence, one deploy, zero backups: the whole entry.
    return (
        "On Friday night I deployed straight to production, "
        "the database had no backup, and the only thing scarier "
        "than the error log was the silence in the team chat after "
        "I typed 'I think I deleted prod'."
    )


def main() -> None:
    text = story()
    target = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)
    sys.stdout.write(text + "\n")


if __name__ == "__main__":
    main()
