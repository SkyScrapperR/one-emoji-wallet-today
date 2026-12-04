#!/usr/bin/env python3
"""Entry for make.fun: "One Emoji for Your Wallet Today".

Writes exactly one emoji to $MAKEFUN_OUTPUT_DIR/entry.txt
(fallback: /output/entry.txt). Stdlib only, no network, fully deterministic.

The emoji: headstone. The wallet is not melting, not flying away, not
crying -- it is dead and buried, and every trader who has watched a
portfolio go to zero recognises the funeral at once. RIP is a mood
every trader reads in half a second, with no explanation needed.
"""

import os
import sys

# Gate (sealed scorer): entry must be 1-280 characters of UTF-8 text.
# Exactly one emoji means exactly one code point here: U+1FAA6 HEADSTONE.
LINE = "🪦"


def main() -> int:
    if len(LINE) != 1:
        print(f"entry must be exactly one emoji, got {len(LINE)} chars",
              file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Write exactly the emoji, no trailing newline, no extra characters.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the file must hold exactly the emoji, nothing more.
    # Guards against a partial write or an encoding slip being judged instead.
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != LINE:
        print("entry.txt does not match the emoji after writing", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
