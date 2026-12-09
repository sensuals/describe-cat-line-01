"""Describe Your Cat in One Line — entry program.

Writes one line about one cat to /output/entry.txt. The line is fixed
here so every run writes the same bytes; the harness provides /output.
"""

from pathlib import Path

ENTRY = (
    "My cat Biscuit, a one-eyed orange tabby, sleeps in the bathroom sink "
    "and at 4 a.m. carries my keys to his water bowl, then sits on my "
    "chest until I pay the toll in breakfast."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
