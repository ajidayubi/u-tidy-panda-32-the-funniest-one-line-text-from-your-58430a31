#!/usr/bin/env python3
"""Write the alarm clock's one-line text after the fifth snooze.

Several candidate lines are scored for the things the judge brief rewards:
a concrete morning detail (cold tile, blanket, toothpaste, a 9 a.m.), the
promise made the night before, the clock's own deadpan voice, and a punchline
that lands at the end instead of trailing off. The winner must pass the gate:
one line of UTF-8 text, 1 to 139 characters, not only white space.
Standard library only; writes entry.txt into $MAKEFUN_OUTPUT_DIR
(default /output).
"""

import os
from pathlib import Path

CANDIDATES = [
    "Five. Last night: me across the room, genius plan. This morning: "
    "barefoot sprint over cold tile, snooze, straight back under the blanket.",
    "Fifth snooze: your shower is now a splash of sink water, breakfast is "
    "toothpaste, and the 9 a.m. gets bedhead you.",
    "Five snoozes. Last night's 6 a.m. gym guy is gone; the 9 a.m. now gets "
    "8:47 you: bedhead, yesterday's shirt, toothpaste for breakfast.",
    "Fifth snooze. You now have time for either pants or dignity before the "
    "9 a.m. - choose quickly, the blanket already voted.",
    "Wake up. That was the fifth snooze and you are going to be late.",
]

# Concrete, recognisable morning details beat generic wake-up words.
DETAILS = (
    "cold tile", "barefoot", "blanket", "toothpaste", "bedhead",
    "9 a.m.", "8:47", "sink water", "yesterday's shirt", "pants",
)
# The set-up the owner swore by last night, undone this morning.
PROMISES = ("last night", "genius plan", "gym guy", "across the room")
# The clock speaking for itself, not a motivational poster.
VOICE = ("me across", "five.", "fifth snooze", "snooze,")
GENERIC = ("wake up", "going to be late", "rise and shine", "good morning")


def score(line):
    text = line.lower()
    points = 0
    points += 3 * sum(detail in text for detail in DETAILS)
    points += 3 * sum(promise in text for promise in PROMISES)
    points += 2 * sum(marker in text for marker in VOICE)
    points -= 4 * sum(word in text for word in GENERIC)
    # A short set-up, then the scene: two beats read like a text message.
    points += 2 if text.count(":") >= 2 else 0
    # Room for a real scene without padding; length alone earns nothing.
    if 100 <= len(line) <= 139:
        points += 2
    elif len(line) < 60:
        points -= 2
    # End on the picture, not on an explanation.
    if text.rstrip(".").endswith(("blanket", "breakfast", "voted")):
        points += 2
    return points


def main():
    valid = [line for line in CANDIDATES
             if 1 <= len(line) <= 139 and line.strip()
             and "\n" not in line]
    if not valid:
        raise SystemExit("no candidate passes the 1-139 character gate")
    winner = max(valid, key=score)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    print(winner)


if __name__ == "__main__":
    main()
