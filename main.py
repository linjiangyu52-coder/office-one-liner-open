"""The Office One-Liner Open entry.

A small program that writes one original joke about office life to
/output/entry.txt. Deterministic, standard library only.

Before writing, it checks the competition gate itself: the text must be
UTF-8, 1 to 280 characters, and more than whitespace. It also refuses
the stock office lines the judge calls out as stale, so the entry that
ships is a fresh line, not a meeting-room cliche.
"""

import sys

JOKE = (
    "The new intern asked where the bathroom was, so I sent her a "
    "calendar invite \u2014 she showed up on time, brought a notebook, "
    "and waited by the door for someone to unmute her."
)

# Lines the judge names as stock; a fresh entry must not lean on them.
STOCK_LINES = (
    "circling back",
    "per my last email",
    "thinking outside the box",
)


def check_gate(text: str) -> None:
    """Raise ValueError unless the text passes the competition gate."""
    if not isinstance(text, str):
        raise ValueError("entry must be text")
    if not (1 <= len(text) <= 280):
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-280")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    lowered = text.lower()
    for stock in STOCK_LINES:
        if stock in lowered:
            raise ValueError(f"entry leans on a stock line: {stock!r}")


def main(argv=None) -> None:
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = argv[0] if argv else "/output/entry.txt"
    check_gate(JOKE)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(JOKE)
    print(f"wrote {len(JOKE)} characters to {out_path}")


if __name__ == "__main__":
    main()
