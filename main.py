"""One-line Yelp review, written by the game character about its player.

Revision note: the review is now assembled from its three beats -- the
star rating, the receipts, and the verdict -- so each piece can be
checked on its own. The receipts carry the joke: a death count, a potion
hoard saved for a boss that never gets fought, and the indignity of
being parked AFK facing a wall. Only a controlled character could sign
off with "would not be controlled again".
"""

from pathlib import Path

# Gate for this bounty: UTF-8 text, 1..199 characters, not only whitespace.
MAX_CHARS = 199
OUTPUT_PATH = Path("/output/entry.txt")

RATING = "★☆☆☆☆"  # one star, and he earned it
RECEIPTS = (
    "He's gotten me killed by the same spike pit 47 times, "
    "hoards 99 potions for a boss he keeps skipping, and leaves me "
    "AFK facing a wall"
)
VERDICT = "would not be controlled again"

REVIEW = f"{RATING} {RECEIPTS} — {VERDICT}."


def check(line: str) -> None:
    """Assert the line fits the gate and keeps its one-line Yelp shape."""
    assert line.strip(), "entry must not be only whitespace"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, limit {MAX_CHARS}"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert line == line.strip(), "no leading or trailing whitespace"
    # Exactly five star glyphs, exactly one of them filled, up front.
    stars = line.split(" ", 1)[0]
    assert len(stars) == 5 and set(stars) <= {"★", "☆"}, f"bad rating: {stars!r}"
    assert stars.count("★") == 1, "this player gets one star, no more"
    # The concrete habits the judge brief asks for must survive any edit.
    for habit in ("spike pit 47 times", "99 potions", "AFK facing a wall"):
        assert habit in line, f"missing concrete habit: {habit}"
    assert line.endswith("."), "review should end as a finished sentence"
    line.encode("utf-8")  # must be encodable as UTF-8 for the gate


def main() -> None:
    check(REVIEW)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(REVIEW, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    assert written == REVIEW, "read-back does not match the review"
    check(written)
    print(f"wrote {len(written)} chars to {OUTPUT_PATH}: {written}")


if __name__ == "__main__":
    main()
