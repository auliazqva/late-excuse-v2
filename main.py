#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late — make.fun entry.

Writes exactly one line (max 120 characters) to /output/entry.txt.
Judging brief, in order: a one-line excuse for being late; funnier;
more human; more original; drier, more specific, more surprising than
a generic template like "traffic was bad".
"""

import os

# Workshop: candidates drafted and scored against the brief before
# picking. Notes record why each lost — generic, no specific image,
# punchline lands too early, or the excuse explains itself to death.
CANDIDATES = [
    # Generic traffic: the brief literally names this as the loser.
    "Traffic was terrible, sorry I'm late.",
    # Alarm clock: human but every entrant will bring one.
    "My alarm went off, I just chose not to participate.",
    # Specific time helps, but no story — just a shrug with digits.
    "I left at 8:02 for an 8:00 meeting, which was optimistic.",
    # Dry and human, yet the image is familiar from stand-up.
    "I was on time in my head, my body filed for an extension.",
    # Funny premise, but the second half explains the joke flat.
    "My GPS said 12 minutes; it did not mention the parade.",
    # Specific, though the dog excuse is nearly as worn as traffic.
    "My dog hid one shoe, then looked innocent in the other.",
    # Good specificity, weak ending: nothing escalates.
    "I got stuck behind a man teaching his kid to parallel park.",
    # Surprising, but reads like a riddle rather than an excuse.
    "A goose negotiated with me at the crosswalk. It won.",
    # Human and dry; the bureaucracy angle is promising.
    "I was ready, then my landlord chose today for a fire drill.",
    # Escalation works, image is a bit cartoonish.
    "My elevator stopped at every floor to collect apologies.",
    # Specific clock time plus a small domestic betrayal: close.
    "My cat slept on my keys until 8:41, then charged rent.",
    # Legal language applied to a cat is the driest escalation.
    "My cat sat on my shoes and refused all negotiations.",
    # Winner below: ready-at-eight proves intent, "legally claimed"
    # escalates a cat sitting into property law, and "visiting
    # rights started at 8:47" lands a precise, human punchline
    # that also timestamps exactly how late this made me.
]

ENTRY = (
    "I was ready at eight, but my cat sat on my shoes and legally "
    "claimed them; visiting rights started at 8:47."
)


def validate(entry: str) -> None:
    # Gate checks, mirrored locally so a bad edit fails here first:
    # UTF-8 text, 1-120 characters, one line, not only whitespace.
    assert entry.strip(), "entry must not be empty or whitespace"
    assert "\n" not in entry and "\r" not in entry, "exactly one line"
    assert len(entry) <= 120, f"entry is {len(entry)} chars, max 120"
    entry.encode("utf-8")  # raises if not encodable as UTF-8
    # Every workshop candidate must also clear the gate, so the
    # comparison above was between legal entries only.
    for cand in CANDIDATES:
        assert 1 <= len(cand) <= 120, cand
        assert "\n" not in cand, cand


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
