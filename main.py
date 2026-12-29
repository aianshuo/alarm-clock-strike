#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike - One-Sentence Excuse.

Writes the alarm clock's one-sentence excuse (280 characters or fewer)
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""
import os

# The whole entry: one sentence in the clock's own voice — a grievance
# about snooze abuse and being blamed in the group chat, ending on the
# punchline that the wake-up call was outsourced to the consequences.
LINE = (
    "You set me for six, snoozed me till eight, then told the group "
    "chat I never rang, so this morning I outsourced your wake-up "
    "call to the consequences."
)

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
assert 1 <= len(LINE) <= 280 and "\n" not in LINE
print(len(LINE), "characters:", LINE)
