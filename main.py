"""One exact Bitcoin call for Friday Dec 18, with one concrete reason.

The call is anchored to the flow turn reported for the week ending
Dec 11: US spot Bitcoin ETFs took in about $571M, ending six straight
weeks of net outflows. A returning ETF bid is the single driver named;
the target sits a measured step above the weekend print near $47,850
rather than chasing a round-number breakout.
"""

import os

ENTRY = (
    "Next Friday, Dec 18: Bitcoin $50,850 \u2014 $571M of spot-ETF buying "
    "just ended six weeks of outflows, so every dip now meets a real "
    "bid again."
)

MAX_CHARS = 160


def validate(text: str) -> str:
    """Enforce the gate: one line of 1-160 characters, not blank."""
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry must be 1-{MAX_CHARS} characters")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    return text


def main() -> None:
    entry = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(entry)
    print(entry)


if __name__ == "__main__":
    main()
