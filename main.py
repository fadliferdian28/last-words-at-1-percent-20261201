# SPDX-License-Identifier: MIT
"""Last Words at 1 Percent — writes the entry line to the output file.

The entry is a single line: a phone's last words as its battery hits 1%.
Stdlib only. Writes directly to the destination file, never via a temp
or staging file inside the output directory.
"""

import hashlib
import os
import shutil
import sys
from pathlib import Path

ENTRY = "Low Power Mode was my cry for help. You opened TikTok."

EXPECTED_SHA256 = hashlib.sha256(ENTRY.encode("utf-8")).hexdigest()


def main() -> int:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    dest = out_dir / "entry.txt"
    text = ENTRY.encode("utf-8")
    if len(text.decode("utf-8")) < 1 or len(text.decode("utf-8")) > 200:
        print("entry must be 1-200 characters", file=sys.stderr)
        return 1
    if text.decode("utf-8").count("\n") != 0:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if hashlib.sha256(text).hexdigest() != EXPECTED_SHA256:
        print("entry hash mismatch", file=sys.stderr)
        return 1
    try:
        with open(dest, "wb") as fh:
            fh.write(text)
    except shutil.SameFileError:
        pass
    # Read back what was written and confirm it is exactly the entry.
    if dest.read_bytes() != text:
        print("read-back mismatch", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
