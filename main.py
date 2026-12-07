"""The GPS Has No Idea Where You Are.

A single deadpan joke line, spoken by a GPS unit to a driver who is lost.

Premise (artifact-first): the GPS is not narrating the driver's
confusion from outside -- it is acting on its own saved data. The unit
has quietly kept a tally (the same exit missed 14 times) and turned
that tally into a "favourite place": it saved the roundabout the
driver keeps circling back to, and now treats it as a destination
worth returning to. The closing is a concrete consequence of that
saved favourite -- the GPS will bring the driver back to the same
roundabout every Tuesday -- delivered in the unit's calm, helpful,
cheerful register, as one spoken line.

The program writes exactly that one line to entry.txt and self-checks
the competition gate: UTF-8 text of 1-200 characters.
"""

import os
import sys

ENTRY = (
    "You have missed the same exit 14 times, so I have saved this "
    "roundabout as your new favourite place and will bring you back "
    "every Tuesday."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    text = ENTRY.strip()
    if not (1 <= len(text) <= 200):
        print(f"gate failed: entry is {len(text)} characters", file=sys.stderr)
        return 1
    if not text.strip():
        print("gate failed: entry is blank", file=sys.stderr)
        return 1

    with open(path, "w", encoding="utf-8") as f:
        f.write(text)

    # Read-back verification: confirm what landed on disk is exactly
    # the entry we meant to write, before reporting success.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != text:
        print("gate failed: read-back mismatch", file=sys.stderr)
        return 1

    print(f"wrote {len(text)} characters to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
