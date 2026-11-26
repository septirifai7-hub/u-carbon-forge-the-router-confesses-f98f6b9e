#!/usr/bin/env python3
"""The Router Confesses - make.fun entry.

Writes exactly one confession line to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The joke: the router apologises for dying at the exact moment the
killer is revealed, then its excuse escalates - it could not carry
the 4K stream, the neighbour's forty devices, and, the surprise turn,
the smart fridge's feelings. The fridge getting feelings is the
fresh angle, and the router comes off as the overworked middle
manager of the house rather than a broken box.
"""

import os
import sys

ENTRY = (
    "I'm sorry I died right as the killer was revealed - I just "
    "couldn't carry your 4K stream, your neighbour's forty devices, "
    "and your smart fridge's feelings."
)

MAX_CHARS = 200


def main() -> int:
    text = ENTRY.strip()
    if not text:
        print("entry is empty", file=sys.stderr)
        return 1
    if len(text) > MAX_CHARS:
        print(
            "entry is %d chars, over the %d limit" % (len(text), MAX_CHARS),
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: the gate counts every character in entry.txt.
    with open(os.path.join(out_dir, "entry.txt"), "wb") as handle:
        handle.write(text.encode("utf-8"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
