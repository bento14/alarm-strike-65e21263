#!/usr/bin/env python3
"""Your Alarm Clock Went on Strike (make.fun entry).

One sentence, written to entry.txt and nothing else: no trailing
newline, no second sentence, no explainer. Before writing, the program
proves the line passes the competition gate (UTF-8, 1 to 280
characters, not only whitespace) and dies loudly instead of shipping a
line that would fail.

The excuse is a grudge made literal: the owner hit snooze nine times
and told his boss the clock never went off, so this morning the clock
finally didn't. Second editing pass replaced the softer "I stayed
silent" with "I went on strike" so the strike is explicit in the
clock's own voice, and cut "then" so the payoff lands sooner.
"""

import os
import sys

MAX_CHARS = 280

# The line in its three beats: the strike, the grievance, the payoff.
STRIKE = "I went on strike because you hit snooze nine times yesterday"
LIE = "and told your boss I never went off"
PAYOFF = "so this morning I finally didn't."


def build_line():
    """Join the three beats into the single entry sentence."""
    return "%s %s, %s" % (STRIKE, LIE, PAYOFF)


def resolve_output_path():
    """The grader's /output, or MAKEFUN_OUTPUT_DIR when running locally."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def check_gate(line):
    """Mirror the sealed gate: UTF-8, 1..280 chars, not only whitespace."""
    if not line.strip():
        raise ValueError("entry line is only whitespace")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError("entry line is %d chars, gate is 1..%d"
                         % (len(line), MAX_CHARS))
    line.encode("utf-8")  # raises if not encodable
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    # One sentence only: exactly one full stop, at the very end.
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # Guard the beats the judge reads: explicit strike first, the
    # finally-didn't payoff last, so a later tweak cannot flatten it.
    if not line.startswith("I went on strike because you hit snooze"):
        raise ValueError("entry must open as the clock's strike excuse")
    if not line.endswith("I finally didn't."):
        raise ValueError("entry must land on the finally-didn't payoff")


def main():
    line = build_line()
    check_gate(line)
    path = resolve_output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # Read back byte for byte: what the judge opens must be exactly
    # the one sentence checked above, no newline added by the write.
    with open(path, "rb") as f:
        written = f.read()
    if written != line.encode("utf-8"):
        raise ValueError("entry.txt does not match the checked line")
    return 0


if __name__ == "__main__":
    sys.exit(main())
