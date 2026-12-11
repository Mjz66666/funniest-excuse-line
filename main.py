"""Write the chosen make.fun bounty entry."""

import os

LINE = "I was ready at 8, but my elevator got stuck between floors with a violinist, and leaving mid-performance felt rude."


def validate(line: str) -> None:
    if not 1 <= len(line) <= 120:
        raise ValueError("The excuse must contain 1–120 characters.")


def write_entry(line: str) -> None:
    output_dir = os.path.abspath(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as output:
        output.write(line + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    validate(LINE)
    write_entry(LINE)
