"""Reproduce user-tested v0.41 from exact v0.37, without distributing a ROM."""
import argparse
import hashlib
from pathlib import Path

BASE_SHA = "f88d5b0798e3d89386c9354f1bac8ecbd9a038fe3c8ff0883c1c150ce92ab1d6"
FINAL_SHA = "bbd9cff5ffec57f48c9b44ced2f1d26fd556ad5375da199ba14b1fc11924d1d6"

def sha(data):
    return hashlib.sha256(data).hexdigest()

def build(base):
    if sha(base) != BASE_SHA:
        raise ValueError("Expected exact v0.37 ROM")
    b = bytearray(base)
    # Repurpose two unused deployment IDs; assign generic class portraits.
    for p, uid in [(0x3d7fc,0xb1),(0x3d86f,0xb6)]:
        b[p:p+13] = bytes([3,uid,0,0xb0,0,0x22,0xff,20,0,0xff,0,0xff,0xff])
    for uid in (0xb1,0xb6):
        p=0xb9a88+2*(uid-1)
        b[p:p+2]=bytes.fromhex("d200")
    # Repurposed name slot, shared by both guards.
    b[0x39954:0x3995b]=bytes.fromhex("65838a815b0000")
    # Arvis faction: retain AI group 1, append target-all-foes group 2.
    b[0x108295:0x108297]=bytes.fromhex("20f6")
    b[0x10f620:0x10f628]=bytes.fromhex("d88190a68190ffff")
    # Retain the historical v0.40 relocated turn-2 script (unreferenced in v0.41).
    extra=bytes.fromhex("4a49b1004a49b60024b10003390c390c0406822924b60003390e390e040602292afd")
    old=bytes(b[0x318344:0x318392])
    b[0x30ff16:0x30ff16+len(old)+len(extra)]=old[:-11]+extra+old[-11:]
    # Relocate opening event and append guards to shared end path.
    free=0x2ffd8b
    event=bytearray(b[0x318000:0x31815a]+extra+b[0x31815a:0x318163])
    for target in (0x8157,0x815a):
        needle=bytes([2])+target.to_bytes(2,"little")
        assert event.count(needle)==1
        pos=event.index(needle)
        event[pos+1:pos+3]=((free&0xffff)+target-0x8000).to_bytes(2,"little")
    b[free:free+len(event)]=event
    b[0xfe8c2:0xfe8c5]=bytes.fromhex("8bfdaf")
    # Original Lex/Azelle event remains referenced.
    assert b[0xfe8cb:0xfe8ce]==bytes.fromhex("4483b1")
    b[0xffdc:0xffe0]=bytes.fromhex("ffff0000")
    c=sum(b)&0xffff
    b[0xffdc:0xffe0]=(c^0xffff).to_bytes(2,"little")+c.to_bytes(2,"little")
    if sha(b)!=FINAL_SHA:
        raise ValueError("Output SHA256 mismatch")
    return b

if __name__=="__main__":
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("source",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    with a.output.open("xb") as f:
        f.write(build(a.source.read_bytes()))
    print("Verified v0.41 SHA256:",FINAL_SHA)
