"""Write the one-line entry to /output/entry.txt."""

import os

LINE = 'refactor!: rewrote auth in a custom DSL I invented at 3:14 a.m., deleted the docs so you stay agile, and yes, prod is the test suite now.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(tmp, 0o644)
    os.replace(tmp, "/output/entry.txt")


if __name__ == "__main__":
    main()
