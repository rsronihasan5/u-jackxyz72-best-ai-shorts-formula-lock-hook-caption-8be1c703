#!/usr/bin/env python3
"""Best AI Shorts Formula - Lock Hook, Caption & Retention - make.fun entry.

Writes one compact, repeatable formula for making AI Shorts to
/output/entry.txt. Stdlib only, deterministic, byte-identical output.

The formula (279 chars) names the hook template for the first two
seconds, the caption system, the second-by-second retention beat map,
and the exact tool chain - applied beat by beat to the example Short
"I Let My AI Farm a Testnet While I Slept" (06:00 alarm, wallet that
moved overnight, 02:00 / 03:30 / 05:00 beats, the one thing that went
wrong, the balance now, and the question tomorrow's Short answers).

Lock by lock, as the entry text encodes them:
  Hook: 0-2s alarm close-up + on-screen line + first spoken line, with
    the balance hidden as the open loop ("Loop: $ hidden").
  Captions: word-by-word, white, yellow on $ amounts and times (the
    numbers are what the eye hunts), placed low ("low").
  Retention: one line per beat (02:00 / 03:30 / 05:00), the failure
    re-hooks at 24s, the balance is revealed at 28s of a 30s Short
    ("28s/30") and the Short closes on "Tomorrow?", the question the
    next Short answers - the loop carries into the series.
  Tool chain: ChatGPT script, ElevenLabs voice, CapCut captions and
    cut, 1080p30, a cut every 1.5s - rerunnable tomorrow.
"""

import os
import sys

ENTRY = (
    "0-2s: alarm 06:00, 'My AI farmed while I slept', voice 'It earned "
    "while I slept, then broke.' Loop: $ hidden. Caps: word-by-word "
    "white, yellow $/times, low. Beats 02:00/03:30/05:00 1 line ea; fail "
    "re-hook 24s; 28s/30 reveal+'Tomorrow?' Tools: GPT+11Labs+CapCut "
    "1080p30, cut 1.5s."
)

OUTPUT_PATH = "/output/entry.txt"


def gate_errors(text: str) -> list:
    """Return every gate failure for the entry text (empty = valid)."""
    errors = []
    if not (1 <= len(text) <= 280):
        errors.append(f"length {len(text)} not in 1..280")
    if text != text.strip():
        errors.append("leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        errors.append("must be a single line")
    if not text.strip():
        errors.append("only white space")
    return errors


def fail(errors: list) -> int:
    for error in errors:
        print(f"gate failed: {error}", file=sys.stderr)
    return 1


def write_entry(text: str, path: str) -> None:
    """Write the entry, cleaning only the output dir's contents."""
    out_dir = os.path.dirname(path)
    os.makedirs(out_dir, exist_ok=True)
    for name in os.listdir(out_dir):
        entry_path = os.path.join(out_dir, name)
        if os.path.isfile(entry_path) or os.path.islink(entry_path):
            os.remove(entry_path)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)


def main() -> int:
    errors = gate_errors(ENTRY)
    if errors:
        return fail(errors)
    write_entry(ENTRY, OUTPUT_PATH)
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        return fail(["re-read does not match entry"])
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
