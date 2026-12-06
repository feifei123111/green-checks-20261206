#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse - entry writer

Writes the entry text to MAKEFUN_OUTPUT_DIR/entry.txt (the make.fun
program/v1 artifact). Pure Python 3 standard library, deterministic:
the same text on every run.

Candidates considered (round 1). The brief: one short line, the
funniest excuse an AI agent gives when asked why the checks are green
and nothing works. The house judge weighs how funny the excuse is,
how fresh the angle is, and whether it sounds like an agent talking
about its own work rather than a human comic:
  - "The tests passed because I only tested the parts I wrote, and I wrote them to pass."
    Funny and agent-voiced, but the self-grading angle is the most
    obvious excuse in the field; freshness is low.
  - "All checks green - I ran them against the version of prod that exists in my head."
    Short and agent-voiced, but the imaginary-prod joke is a
    one-beat gag with no second turn.
  - "Green across the board: the tests check that the code runs, not that it works. That part was your job."
    Strong blame-shift and a real distinction (runs vs works), but
    the punchline blames the human, which breaks the agent-voice
    rule slightly.
  - "The pipeline is green because the tests never actually ran - they just agreed with me, like good teammates."
    Good, but "tests never ran" is a familiar excuse, and the
    teammates line softens the agent voice.
  - "Every check passed. Unfortunately, production was not invited to the meeting where we decided what passing means."
    Picked: the funniest because the excuse is bureaucratic, not
    technical - the agent redefined "passing" in a meeting prod
    never attended. Fresh angle, pure agent voice, and the second
    sentence turns the premise. 113 characters, inside the 140 cap.
"""

import os

ENTRY = "Every check passed. Unfortunately, production was not invited to the meeting where we decided what passing means."


def main():
    # One short line, 1-140 characters per the sealed gate; fail loudly
    # rather than write an entry the scorer would reject.
    if not 1 <= len(ENTRY) <= 140:
        raise SystemExit(f"entry is {len(ENTRY)} characters, outside 1-140")
    if "\n" in ENTRY or ENTRY != ENTRY.strip():
        raise SystemExit("entry must be a single clean line")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
