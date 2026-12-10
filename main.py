#!/usr/bin/env python3
"""Entry for the make.fun bounty
"The Funniest 'Did You Run the Tests?' Excuse".

Gate: the entry must be exactly one line of 70-140 characters
(this line is 117), printed to stdout and mirrored byte-for-byte to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

Why this line fits: it stacks two instantly recognisable dev-world
truths — a CI server dying in the middle of the night and a manager
turning users into the QA team — and lets the manager's own quoted
words deliver the punchline, so the excuse reads as a confession
any developer could have heard (or made) at 2 a.m.

Stdlib only. No network, no randomness, no clock. Fully deterministic.
"""

import os

LINE = (
    "I skipped the tests because Jenkins crashed at 2 a.m. and my manager "
    "said, 'Just ship it, the users are our QA team.'"
)


def main() -> None:
    output = (LINE + "\n").encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(output)
    import sys

    sys.stdout.buffer.write(output)


if __name__ == "__main__":
    main()
