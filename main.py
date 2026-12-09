"""Describe Your Cat in One Line — entry program.

One cat, one line: Briar's scarred left hind leg is why nine
days of limping at home scared me, why both back legs went
under the X-ray, and why the verdict still stings — a normal
walk for the vet, a $180 bill for me, and 'dramatic' in red
ink on file. The line is fixed here so every run writes the
same bytes.
"""

from pathlib import Path

ENTRY = (
    "Briar, a tabby with a scarred left hind leg, limped 9 days "
    "at home, walked normally once the vet saw her, leaving with "
    "X-rays clearing both back legs, a $180 bill, and 'dramatic' "
    "in red ink on file."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
