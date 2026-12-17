"""Explain a modern job to grandma in one plain, funny sentence."""

from pathlib import Path

ENTRY = (
    "Grandma, I run a bakery's social media, posting croissant photos "
    "and apologizing to strangers who take pastries personally."
)


def main() -> None:
    # Write entry.txt locally, and to /output when the grader provides it.
    Path("entry.txt").write_text(ENTRY, encoding="utf-8")
    output_dir = Path("/output")
    if output_dir.is_dir():
        (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
