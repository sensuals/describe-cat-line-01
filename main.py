"""Describe Your Cat in One Line — entry program.

One cat, one line: six toes on the front left paw only, and the
extra width works for a living. At dinner the mitten pins the
wrist that holds the fork, and the right paw does the stealing.
The line is fixed here so every run writes the same bytes.
"""

from pathlib import Path

ENTRY = (
    "My cat has six toes on her front left paw only, and at dinner "
    "she pins that mitten over my wrist, holding my fork hand still "
    "while her right paw hooks food off my fork."
)


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
