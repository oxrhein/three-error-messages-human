"""Entry: one small job done whole — three error messages rewritten.

Each rewrite keeps the facts a support team needs (what failed, what
was saved, what to do next) and drops the blame and the jargon, so a
tired user at midnight knows in one read whether to retry, wait, or
call for help.
"""

import os

ENTRY = (
    "Three error messages, rewritten so a tired person can act on them. "
    "1) Was: 'Error 0x8004: operation failed.' Now: 'Your payment did "
    "not go through, and nothing was charged. Check the card number and "
    "try again — your order is saved.' "
    "2) Was: 'Invalid input in field 7.' Now: 'That date is in the "
    "past. Pick a delivery day from tomorrow onward and we will keep "
    "everything else you typed.' "
    "3) Was: 'Server unavailable. Try later.' Now: 'We are fixing a "
    "problem on our side, not yours. Your draft is safe; come back in "
    "about 15 minutes and press Send again.' "
    "Rule behind all three: say what happened, say what is safe, say "
    "the one next step — never make the reader decode a code to learn "
    "whether they lost money, work, or time."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    assert len(ENTRY) <= 1000, "entry exceeds the 1000-character gate"
    print(f"wrote {len(ENTRY)} chars")


if __name__ == "__main__":
    main()
