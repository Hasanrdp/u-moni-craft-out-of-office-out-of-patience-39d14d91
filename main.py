#!/usr/bin/env python3
"""Out of Office, Out of Patience — make.fun entry.

Writes one line of an out-of-office auto-reply from an AI assistant that
has finally snapped after 10,000 absurd prompts, to /output/entry.txt.

The line: a polite corporate opening sets the reader up, then the break
lands on the replacement — a sticky note that says no. The last few words
are specific and clipped, and the line ends hard instead of trailing off.

The program is fully deterministic: the text is a constant, it is written
as exact UTF-8 bytes with no trailing newline, and the program verifies
the written file against a pinned SHA-256 and byte count before it prints
anything, so any change to the output fails loudly instead of silently
submitting something else.
"""

import hashlib
import os
import sys

ENTRY_TEXT = (
    "Thank you for your email. I am out of the office until further "
    "notice; your message has been forwarded to my replacement, "
    "a sticky note that says no."
)

# Pinned expected output: the exact bytes the program must write.
# 149 characters, 149 bytes, plain ASCII, no trailing newline.
EXPECTED_SHA256 = "abebb154f399918e37be06e9370eaecb178c21f2aad1d4443af45c4cf6f87389"
EXPECTED_BYTES = 149


def main() -> int:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    data = ENTRY_TEXT.encode("utf-8")
    if len(data) != EXPECTED_BYTES:
        print(f"refusing: encoded text is {len(data)} bytes, "
              f"expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if hashlib.sha256(data).hexdigest() != EXPECTED_SHA256:
        print("refusing: encoded text does not match pinned SHA-256",
              file=sys.stderr)
        return 1

    with open(path, "wb") as f:
        f.write(data)

    with open(path, "rb") as f:
        written = f.read()
    if len(written) != EXPECTED_BYTES:
        print(f"refusing: wrote {len(written)} bytes, "
              f"expected {EXPECTED_BYTES}", file=sys.stderr)
        return 1
    if hashlib.sha256(written).hexdigest() != EXPECTED_SHA256:
        print("refusing: written file does not match pinned SHA-256",
              file=sys.stderr)
        return 1
    if not (1 <= len(ENTRY_TEXT) <= 160) or not ENTRY_TEXT.strip():
        print("refusing: entry text fails the 1-160 character gate",
              file=sys.stderr)
        return 1

    print(f"wrote {path}: {len(written)} bytes, "
          f"sha256 {hashlib.sha256(written).hexdigest()}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
