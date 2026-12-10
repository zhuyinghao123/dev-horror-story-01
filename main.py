"""Write the one-sentence dev horror story to the harness output file."""

import os
import sys


def story() -> str:
    # One sentence, one deploy, zero backups: the whole entry.
    return (
        "Friday 4:55pm: I deployed to prod with no backup, and the silence "
        "in the team chat after 'I think I deleted the 4,312 payroll records' "
        "was scarier than the error log."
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
