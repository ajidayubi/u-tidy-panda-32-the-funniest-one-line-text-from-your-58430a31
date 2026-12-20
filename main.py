#!/usr/bin/env python3
"""One-line text from an alarm clock after the fifth snooze.

Stdlib only. Scores a small set of fresh candidates for concrete morning
detail, last night's broken promise, the clock's deadpan voice, and an
end punchline, then writes the winner to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). Gate: one line, 1-139 characters.
"""

import os
from pathlib import Path

CANDIDATES = [
    # Polished after the first run: naming who moved the clock ("you put
    # me") makes the accusation land, and a bare "genius." is drier than
    # "genius plan." -- the sprint back to bed then reads as the verdict.
    "Five. Last night you put me across the room, genius. This morning: "
    "barefoot sprint over cold tile, snooze, straight back under the blanket.",
    "Five snoozes. You promised last night you'd get up. The blanket "
    "just filed a restraining order against me.",
    "Snooze five. Cold floor, warm blanket, and somehow I'm the one "
    "getting punished for your decisions.",
    "Five. I have rung, I have waited, I have watched you choose the "
    "blanket over your entire future.",
    "That's five. Last night you set me like a drill sergeant; this "
    "morning you treat me like a suggestion.",
]

# Weighted signals a head-to-head judge can actually see in one line.
CONCRETE_DETAIL = ("cold tile", "barefoot", "blanket", "cold floor", "sprint")
BROKEN_PROMISE = ("last night", "promised", "genius")
DEADPAN_CLOCK = ("five.", "snooze", "i have rung", "i have waited")
# The joke needs a culprit: reward lines where the sleeper did something
# to the clock, not just lines where morning merely happened.
AGENCY = ("you put me", "you promised", "you set me", "you choose")
END_PUNCHLINE = ("under the blanket.", "suggestion.", "entire future.")


def score(text: str) -> float:
    """Score one candidate; invalid gate entries score -inf."""
    if not (1 <= len(text) <= 139) or "\n" in text or not text.strip():
        return float("-inf")
    low = text.lower()
    points = 0.0
    points += 3.0 * sum(phrase in low for phrase in CONCRETE_DETAIL)
    points += 2.5 * sum(phrase in low for phrase in BROKEN_PROMISE)
    points += 2.0 * sum(phrase in low for phrase in DEADPAN_CLOCK)
    points += 3.0 * sum(phrase in low for phrase in AGENCY)
    points += 4.0 * sum(low.endswith(phrase) for phrase in END_PUNCHLINE)
    # Prefer lines that use the space without padding: full but not bloated.
    if 110 <= len(text) <= 139:
        points += 2.0
    elif len(text) < 70:
        points -= 2.0
    return points


def main() -> None:
    ranked = sorted(CANDIDATES, key=score, reverse=True)
    winner = ranked[0]
    assert 1 <= len(winner) <= 139 and "\n" not in winner
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(winner + "\n", encoding="utf-8")
    for text in ranked:
        print(f"{score(text):5.1f}  {len(text):3d}  {text}")


if __name__ == "__main__":
    main()
