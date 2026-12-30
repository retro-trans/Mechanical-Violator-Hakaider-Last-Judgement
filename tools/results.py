"""Saturn CHR.CHS results sprites. Preserve the directory, palette and exact packet sizes."""
import struct
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

def unpack(data):
    result = bytearray()
    p = 0
    while p < len(data):
        n = data[p]
        p += 1
        assert n
        if n & 128:
            result.extend(data[p:p+1] * ((n & 127) or 128))
            p += 1
        else:
            result.extend(data[p:p+n])
            p += n
    assert p == len(data)
    return result

def pack(data, size):
    # Shortest encoding of each suffix, plus literal packets for exact sizing.
    n = len(data)
    costs = [0] * (n+1)
    choices = {}
    for i in reversed(range(n)):
        options = [(j-i+1+costs[j], j, False) for j in range(i+1,min(i+127,n)+1)]
        for j in range(i+2,min(i+128,n)+1):
            if data[j-1] != data[i]: break
            options.append((2+costs[j],j,True))
        costs[i], *choices[i] = min(options)
    for i in range(n+1):
        count = size-costs[i]-i
        if (i+126)//127 <= count <= i:
            break
    else:
        raise ValueError((size,costs[0]))
    out = bytearray()
    start = 0
    for k in range(count,0,-1):
        length = (i-start+k-1)//k
        out.append(length)
        out.extend(data[start:start+length])
        start += length
    while i < n:
        j,repeat = choices[i]
        if repeat:
            out.extend((128 | ((j-i)&127),data[i]))
        else:
            out.append(j-i)
            out.extend(data[i:j])
        i = j
    assert len(out)==size and unpack(out)==data
    return out

def results():
    path = 'SPR/RES.BIN'
    b = bytearray((Path('work/source')/path).read_bytes())
    assert b[4:11]==b'CHR.CHS'
    offsets = [16+x for x in struct.unpack_from('>15I',b,20)]
    for index,text in enumerate(['Accuracy','Kill Rate','Life Restored'],1):
        a,z = offsets[index:index+2]
        assert b[a:a+2]==bytes([12,24]) and len(unpack(b[a+2:z]))==1152
        im = Image.new('L',(96,24))
        draw = ImageDraw.Draw(im)
        draw.fontmode = '1'
        for size in (16,15,14,13):
            font = ImageFont.truetype('arialbd.ttf',size)
            if font.getlength(text)<=91: break
        assert font.getlength(text)<=91
        draw.text((48,11),text,font=font,anchor='mm',fill=15,stroke_width=1,stroke_fill=14)
        pixels = im.tobytes()
        packed = bytes(h*16+l for h,l in zip(pixels[::2],pixels[1::2]))
        b[a+2:z] = pack(packed,z-a-2)
    return {path:bytes(b)}
if __name__=='__main__': print(len(results()['SPR/RES.BIN']))
