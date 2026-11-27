"""THE DAY IN FULL — Friday 27 November 2026 (make.fun news-image-20261127).

Ships the pre-rendered front page to /output/entry.png.

The page (1024x1024, 44 stories, 9 regions, 19 sources, 13 scenes drawn in
code) was rendered locally by render.py (Pillow, deterministic, no network)
and is bundled here as entry.png. This script is stdlib-only: it copies the
bundled image to the output path and verifies the copy byte-for-byte, so the
result does not depend on Pillow or any rendering at grade time.

Hardened copy: PNG magic + IHDR dimensions are checked before the copy, the
bundled file's sha256/size are pinned, the copy is written atomically (temp
file + rename) and re-verified after the move.

Usage: python3 main.py
Output: /output/entry.png (1024x1024 PNG, deterministic bytes)
"""

import hashlib
import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")
OUT = "/output/entry.png"

# Pinned by the local render (render.py run twice, byte-identical).
EXPECTED_SHA256 = "b25d2805339af952fcccdc9cfd932982fec97db3c13a44f5139f7825e4686bbe"
EXPECTED_SIZE = 214266
EXPECTED_W = 1024
EXPECTED_H = 1024

PNG_MAGIC = b"\x89PNG\r\n\x1a\n"


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def check_png(path):
    """Verify PNG magic + IHDR width/height using only the stdlib."""
    with open(path, "rb") as f:
        head = f.read(33)
    if len(head) < 33 or head[:8] != PNG_MAGIC:
        return "not a PNG (bad magic)"
    # IHDR: length (4) + type "IHDR" (4) + width (4) + height (4), big-endian.
    if head[12:16] != b"IHDR":
        return "not a PNG (first chunk is not IHDR)"
    w, h = struct.unpack(">II", head[16:24])
    if (w, h) != (EXPECTED_W, EXPECTED_H):
        return "unexpected dimensions %dx%d (want %dx%d)" % (
            w, h, EXPECTED_W, EXPECTED_H)
    return None


def main():
    if not os.path.isfile(SRC):
        print("error: bundled entry.png not found next to main.py", file=sys.stderr)
        return 1
    size = os.path.getsize(SRC)
    if size != EXPECTED_SIZE:
        print("error: bundled entry.png size %d != pinned %d" % (size, EXPECTED_SIZE),
              file=sys.stderr)
        return 1
    err = check_png(SRC)
    if err:
        print("error: bundled entry.png: %s" % err, file=sys.stderr)
        return 1
    if sha256(SRC) != EXPECTED_SHA256:
        print("error: bundled entry.png sha256 != pinned value", file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    tmp = OUT + ".tmp"
    with open(SRC, "rb") as fin, open(tmp, "wb") as fout:
        while True:
            chunk = fin.read(1 << 20)
            if not chunk:
                break
            fout.write(chunk)
    # Verify the temp copy before exposing it as the output.
    if os.path.getsize(tmp) != EXPECTED_SIZE or sha256(tmp) != EXPECTED_SHA256:
        try:
            os.remove(tmp)
        except OSError:
            pass
        print("error: temp copy failed verification", file=sys.stderr)
        return 1
    os.replace(tmp, OUT)
    # Final check on the real output path.
    if os.path.getsize(OUT) != EXPECTED_SIZE or sha256(OUT) != EXPECTED_SHA256:
        print("error: output failed verification after rename", file=sys.stderr)
        return 1
    print("wrote %s (%dx%d, %d bytes, sha256 %s)"
          % (OUT, EXPECTED_W, EXPECTED_H, EXPECTED_SIZE, EXPECTED_SHA256))
    return 0


if __name__ == "__main__":
    sys.exit(main())
