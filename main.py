#!/usr/bin/env python3
"""One-line product review of being human, for make.fun.

Writes a single sentence of 25 words or fewer, closing with a star
rating, to /output/entry.txt. Deterministic: same bytes every run.
"""
import hashlib
import os

REVIEW = (
    "Ordered the apex predator; got a creature that apologizes to "
    "chairs it bumps into and fears its own voicemail greeting: "
    "★★☆☆☆"
)
EXPECTED_BYTES = 136
EXPECTED_SHA256 = "6b76dfe5dde5e8d75043f930beb78c5c0b5312f4f70613b1fc97ae2f504090a3"


def main():
    data = (REVIEW + "\n").encode("utf-8")
    if EXPECTED_BYTES:
        assert len(data) == EXPECTED_BYTES, len(data)
        assert hashlib.sha256(data).hexdigest() == EXPECTED_SHA256
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "output"
        os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "wb") as f:
        f.write(data)
    print(REVIEW)
    print(len(data), hashlib.sha256(data).hexdigest())


if __name__ == "__main__":
    main()
