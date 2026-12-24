"""Write the grandpa birthday-surprise picture to /output/entry.png.

The Candles Melted First: grandpa sleeps peacefully in his favorite
armchair, party hat crooked, glasses on the tip of his nose, a snot
bubble rising, while his whole family freezes mid-surprise around him
-- hands clamped over mouths, a grandson with puffed cheeks holding a
party blower to grandpa's ear, cake candles burning down, and the dog
in a party hat staring deadpan at the viewer. No text; the frozen
moment carries the joke.
"""
import os
import shutil
import struct

MAX_BYTES = 1024 * 1024  # competition gate: at most 1 MiB, 1024x1024


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    src = os.path.join(here, "entry.png")
    with open(src, "rb") as fh:
        data = fh.read()
    size = len(data)
    assert data[:8] == b"\x89PNG\r\n\x1a\n", "entry.png is not a PNG"
    width, height = struct.unpack(">II", data[16:24])  # IHDR dimensions
    assert (width, height) == (1024, 1024), f"entry.png is {width}x{height}"
    assert 10000 < size <= MAX_BYTES, f"entry.png is {size} bytes, outside the gate"
    os.makedirs("/output", exist_ok=True)
    shutil.copyfile(src, "/output/entry.png")
    print(f"wrote /output/entry.png ({size} bytes, 1024x1024)")


if __name__ == "__main__":
    main()
