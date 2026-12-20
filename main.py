"""The Funniest One-Line Out-of-Office Auto-Reply.

Writes the single entry line to /output/entry.txt. Revision pass:
the first draft ended on a trailing time-zone shrug, so this version
keeps the real away-message skeleton (away until Monday, urgent
matters to the manager) but compresses it into three beats and ends
on the strongest one -- the auto-reply itself as the only coworker
who answers instantly and helps never. Specific, self-aware, and
the punchline is the last word.
"""

import os

ENTRY = (
    "Out of office until Monday. Urgent matters: my manager. "
    "Everything else: this auto-reply, the only coworker who "
    "answers instantly and helps never."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1-200 characters, one line.
    assert 1 <= len(ENTRY) <= 200 and "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
