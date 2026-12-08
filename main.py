#!/usr/bin/env python3
"""One sentence to grow AgentQuest: a single concrete idea for more badge
mints and more daily check-ins. Writes the sentence to /output/entry.txt.
Deterministic, stdlib only, no network, no randomness."""

import os

# Draft 2 (revision): the first draft's payoff was fuzzy — "mints a badge to
# pay it forward" never said whose badge or why. This version closes the
# loop: the giver earns a named Rescuer badge (itself a mint) and the rescued
# friend's return is the extra daily check-in. One concrete flow change, one
# causal chain, no list.
SENTENCE = (
    "Let a badge holder gift a one-day streak-freeze to a friend who missed "
    "a check-in, so the friend returns tomorrow to keep the streak alive "
    "and the giver earns a Rescuer badge, turning a missed day into a "
    "returning check-in and a new mint."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
