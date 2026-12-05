"""Halley Has Earth Towed."""

from pathlib import Path

ENTRY = (
    "July 28, 2061: Halley's Comet returns after 75 years, finds Earth "
    "in its reserved orbital parking spot, honks once, and Earth ends, towed."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


# Direct execution starts here.
if __name__ == "__main__":
    main()
