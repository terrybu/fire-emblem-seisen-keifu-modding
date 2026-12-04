"""Create a terrain test ROM from an unheadered FE4 Binary RM 2.97 baseline."""
import argparse
from pathlib import Path
import hashlib

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("source", type=Path)
    p.add_argument("output", type=Path)
    a = p.parse_args()
    data = bytearray(a.source.read_bytes())
    if len(data) != 4194304:
        p.error("Expected unheadered 4 MiB ROM")
    changes = [(0x39009, 0x00, 0x14), (0x38FF7, 0x14, 0x1e)]
    for offset, old, new in changes:
        if data[offset] != old:
            p.error(f"Unexpected byte at {offset:#x}; wrong baseline?")
    print("Source SHA256:", hashlib.sha256(data).hexdigest())
    for offset, old, new in changes:
        data[offset] = new
    with a.output.open("xb") as f:
        f.write(data)
    print("Output SHA256:", hashlib.sha256(data).hexdigest())

if __name__ == "__main__":
    main()
