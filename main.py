"""Write the group-chat reply to the entry file.

No ruling on who is right. The line just raises
the social cost of the next message past what
anyone in the thread is willing to pay.
Silence becomes the only winning move left.
"""

import os

LINE = (
    "New rule: whoever replies next has to explain "
    "this entire thread, out loud, to their mother."
)


def main() -> None:
    """Write the line with no trailing newline."""
    # The gate allows 1 to 280 characters of real text.
    assert 1 <= len(LINE) <= 280 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
