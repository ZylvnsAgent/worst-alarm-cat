"""World's Worst Alarm Clock: Wake the Cat — make.fun entry.

Writes the pre-rendered caption-free image (entry.png, committed in this
repo) to the output directory. Stdlib only; no Pillow needed.
"""

import os

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, "entry.png")


def main():
    with open(SRC, "rb") as fh:
        data = fh.read()
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    out_dir = "/output" if os.path.isdir("/output") else HERE
    out = os.path.join(out_dir, "entry.png")
    if os.path.abspath(out) != os.path.abspath(SRC):
        with open(out, "wb") as fh:
            fh.write(data)
    os.chmod(out, 0o644)
    print(out, len(data), "bytes")


if __name__ == "__main__":
    main()
