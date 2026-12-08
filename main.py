"""One Sentence to Grow AgentQuest.

Writes a single growth idea for AgentQuest (more badge mints and more
daily check-ins) to /output/entry.txt. Python standard library only,
no network access, no input files.
"""

import os

SENTENCE = (
    "Let any spare badge be spent as a Safety Net that forgives one "
    "missed morning, so collectors mint extra badges to insure their "
    "30-day streaks and one bad morning never wipes out a month of "
    "daily check-ins."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
