"""Build the emulator-tested v0.37 release from an unheadered Binary RM 2.97 ROM."""
import argparse
import hashlib
from pathlib import Path
from PIL import Image
from compress import compress

BASE_SHA = '14ba24ebde20965fe3d0ed3c9d2bb40787ee56c3865bb2654d3785f3fafbfe36'
FINAL_SHA = 'f88d5b0798e3d89386c9354f1bac8ecbd9a038fe3c8ff0883c1c150ce92ab1d6'
START, END, PALETTE = 0xa75a0, 0xa7b54, 0xca860

def sha(data):
    return hashlib.sha256(data).hexdigest()

def encode_portrait(im, animated=True):
    """48x64 indexed image -> 64 SNES 4bpp tiles, including two mouth frames."""
    if im.mode != 'P' or im.size != (48,64) or max(im.getdata()) > 15:
        raise ValueError('Expected a 48x64 indexed PNG with at most 16 indices')
    layout = [[0]*128 for _ in range(32)]
    for y in range(32):
        for x in range(48):
            layout[y][x] = im.getpixel((x,y))
            layout[y][48+x] = im.getpixel((x,y+32))
    for y in range(16):
        for x in range(32):
            layout[y][96+x] = layout[y+16][96+x] = im.getpixel((x,y+32))
    for off, rows in ([(0,[(6,20,[9,9,12,12,12,12,12,9,9]),(7,21,[5,9,9,9,9,9,5])]),(16,[(6,20,[9,9,12,12,12,12,12,9,9]),(7,19,[5,9,12,12,12,12,12,12,9,5]),(8,21,[5,9,9,9,9,9,5])])] if animated else []):
        for y,x,values in rows:
            layout[off+y][96+x:96+x+len(values)] = values
    raw = bytearray()
    for y in range(0,32,8):
        for x in range(0,128,8):
            for k in (0,2):
                for row in layout[y:y+8]:
                    for plane in (k,k+1):
                        raw.append(sum(((v>>plane)&1)<<(7-j) for j,v in enumerate(row[x:x+8])))
    return raw

def build(base, im):
    if sha(base) != BASE_SHA:
        raise ValueError('Wrong ROM baseline (SHA256 mismatch)')
    raw = encode_portrait(im)
    if sha(raw) != '68bd6e441e4255b7aee170fc501d52c3f7946812454e80a88fe40a114a41d4e0':
        raise ValueError('Portrait tiles do not match approved v0.37')
    comp = compress(raw)
    if len(comp) > END-START:
        raise ValueError('Compressed portrait exceeds original allocation')
    out = bytearray(base)
    out[0x38ff7] = 30
    out[0x39009] = 20
    static = compress(encode_portrait(im, animated=False))
    out[START:START+len(static)] = static
    out[START:START+len(comp)] = comp
    palette = im.getpalette()
    for i in range(1,16):
        r,g,b = (round(v*31/255) for v in palette[3*i:3*i+3])
        out[PALETTE+2*i:PALETTE+2*i+2] = (r|(g<<5)|(b<<10)).to_bytes(2,'little')
    if sha(out) != FINAL_SHA:
        raise ValueError('Output does not match emulator-tested release')
    return out

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('source', type=Path)
    p.add_argument('output', type=Path)
    p.add_argument('--asset', type=Path, default=Path(__file__).resolve().parents[1]/'assets'/'arden'/'arden_v036.png')
    a = p.parse_args()
    im = Image.open(a.asset)
    out = build(a.source.read_bytes(), im)
    with a.output.open('xb') as f:
        f.write(out)
    print('Verified v0.37 SHA256:', sha(out))

if __name__ == '__main__':
    main()
