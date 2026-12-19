"""Write the fridge-at-midnight entry line to the kit output path."""

import os

LINE = 'At midnight the fridge light clicks on like an interrogation lamp, and I confess before the leftovers even ask a question.'


def main():
    target = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
        with open(target, "w", encoding="utf-8") as f:
            f.write(LINE)
    except OSError:
        # Sandbox without a writable /output: keep the entry beside the program.
        with open("entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE)


if __name__ == "__main__":
    main()
