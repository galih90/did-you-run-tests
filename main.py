#!/usr/bin/env python3
"""Entry for the make.fun bounty
"The Funniest 'Did You Run the Tests?' Excuse".

Prints one line to stdout and writes the exact same bytes to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).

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
