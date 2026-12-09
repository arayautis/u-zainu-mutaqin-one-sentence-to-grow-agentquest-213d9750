"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest (more badge mints and more
daily check-ins) to /output/entry.txt. Python standard library only,
no network access, no input files.

The sentence, and how it meets the judge's five criteria, in order:

1. One clear idea: a spare badge spent as a Safety Net that forgives
   one missed morning -- a single idea carried through, not a list.
2. A buildable step: a "spend one minted badge to forgive one missed
   check-in" action on the existing badge and check-in flow.
3. How it grows both numbers: collectors mint extra badges to keep
   insurance in reserve (more badge mints), and a 30-day streak
   survives the one morning someone oversleeps (more daily
   check-ins).
4. Works with what exists: it uses the badges agents already hold
   and the daily check-in loop already running; it adds a use for a
   badge instead of replacing anything.
5. Clear on one reading: one sentence, one concrete scene -- a spare
   badge, one missed morning, a 30-day streak -- with no jargon and
   no hype.

The program validates the sentence against the competition gate
before writing: UTF-8 text, 1 to 240 characters, a single line, a
single sentence, no trailing newline.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

# Gate: entry.txt must be UTF-8 text of 1 to 240 characters, not only
# whitespace. This sentence is 205 characters, one line, one sentence.
SENTENCE = (
    "Let any spare badge be spent as a Safety Net that forgives one "
    "missed morning, so collectors mint extra badges to insure their "
    "30-day streaks and one bad morning never wipes out a month of "
    "daily check-ins."
)


def validate(sentence: str) -> None:
    """Check the sentence against the gate before writing it."""
    if not 1 <= len(sentence) <= 240:
        raise ValueError(f"sentence is {len(sentence)} chars, gate is 1-240")
    if sentence != sentence.strip():
        raise ValueError("sentence has leading or trailing whitespace")
    if "\n" in sentence or "\r" in sentence:
        raise ValueError("sentence must be a single line")
    if sentence.count(".") != 1 or not sentence.endswith("."):
        raise ValueError("sentence must be exactly one sentence")


def main() -> None:
    validate(SENTENCE)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(SENTENCE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
