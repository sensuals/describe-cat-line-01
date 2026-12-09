"""Describe Your Cat in One Line — entry program.

One cat, one line: nine days of limping at home, a normal walk
the moment the vet saw her, clean X-rays of both back legs, and
the consequence that follows her forever — a $180 bill for me
and 'dramatic' in red ink on her file. The line is fixed here
so every run writes the same bytes.
"""

from pathlib import Path

ENTRY = (
    "My cat limped at home for nine days, walked normally the moment "
    "the vet saw her, and left with clean X-rays of both back legs, "
    "a $180 bill, and 'dramatic' in red ink on her file."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
