"""The Microwave's Best Excuse.

A one-line excuse, in the microwave's own voice, for the morning it
stopped heating the food while the plate kept turning. Deterministic,
standard library only, no network: it prints the line and writes it to
/output/entry.txt for the make.fun house judge.
"""

import os

ENTRY = (
    "I turned your plate for three minutes and heated nothing, "
    "because the magnetron quit this morning and I am now just "
    "a very expensive rotating shelf."
)


def main() -> None:
    # The gate allows 1 to 280 characters; fail loudly rather than
    # hand the judge an entry the scorer would mark invalid.
    if not 1 <= len(ENTRY) <= 280:
        raise SystemExit(f"entry is {len(ENTRY)} chars, must be 1-280")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
