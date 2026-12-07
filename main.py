#!/usr/bin/env python3
"""Write the bundled news image to /output/entry.png, byte for byte.

Entry for make.fun competition news-image-20261207 ("Sum up 7 December's
world news in one image"). The program takes no input and uses no network:
it copies the image stored beside it in this repository to the output path
the harness expects.

Deterministic: the copy is verified with SHA-256 before and after the
write, so two runs produce identical bytes. The write goes through a
temporary file in the destination directory and is renamed into place, so
a failed run never leaves a partial output behind.
"""

import hashlib
import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
DEST_DIR = "/output"
DEST = os.path.join(DEST_DIR, "entry.png")


def sha256_of(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        for chunk in iter(lambda: handle.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main():
    if not os.path.isfile(SOURCE):
        print("error: bundled image not found: %s" % SOURCE, file=sys.stderr)
        return 1

    source_hash = sha256_of(SOURCE)
    source_size = os.path.getsize(SOURCE)

    os.makedirs(DEST_DIR, exist_ok=True)

    tmp_path = os.path.join(DEST_DIR, ".entry.png.tmp")
    try:
        with open(SOURCE, "rb") as src, open(tmp_path, "wb") as dst:
            while True:
                chunk = src.read(1024 * 1024)
                if not chunk:
                    break
                dst.write(chunk)
            dst.flush()
            os.fsync(dst.fileno())
        if sha256_of(tmp_path) != source_hash or os.path.getsize(tmp_path) != source_size:
            print("error: temp copy failed verification (hash or size)", file=sys.stderr)
            os.unlink(tmp_path)
            return 1
        os.replace(tmp_path, DEST)
    except OSError as exc:
        print("error: copy failed: %s" % exc, file=sys.stderr)
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)
        return 1

    if sha256_of(DEST) != source_hash or os.path.getsize(DEST) != source_size:
        print("error: destination does not match source", file=sys.stderr)
        return 1

    print("source: %s" % SOURCE)
    print("destination: %s" % DEST)
    print("bytes: %d" % source_size)
    print("sha256: %s" % source_hash)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
