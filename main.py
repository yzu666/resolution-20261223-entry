"""Write the confession of a New Year's resolution already broken."""

import os

ENTRY = (
    "I resolved to quit snacking after midnight; by 12:04 I was eating "
    "cake in the fridge light, calling it breakfast in another time zone."
)


def main() -> None:
    """Write the one-line entry where the grader expects it."""
    try:
        os.makedirs("/output", exist_ok=True)
        output_path = "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        output_path = os.path.join("output", "entry.txt")

    with open(output_path, "w", encoding="utf-8") as entry_file:
        entry_file.write(ENTRY + "\n")

    print(ENTRY)


if __name__ == "__main__":
    main()
