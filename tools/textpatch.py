from disc import *
from PIL import Image,ImageDraw,ImageFont
import struct,re
SRC=Path('work/source')
EN=Path('work/translation/en')
def read(p):return json.loads(p.read_text('utf8'))
def u(n):return struct.pack('>I',n)
def records(i,b):
 rows=read(SRC/f'{i}.json')
 menu=read(EN/'menu.en.json')
 lines=menu[str(i)]
 if i==4:
  rows=rows[1:] # B19C is a code/data value, not dialogue
  for name,n in [('early',320),('middle',320),('late',309)]:
   block=read(EN/f'{name}.en.json')
   assert len(block)==n
   lines.extend(block)
  for key,s in menu['extra'].items():
   y=int(key,16)
   refs=[m.start() for m in re.finditer(re.escape(u(0x605b000+y)),b)]
   t=b[y:].split(b'\0')[0]
   rows.append(dict(id=f'4:{y:05x}',refs=refs,jp=t.decode('cp932'),sha=hashlib.sha256(t).hexdigest()))
   lines.append(s)
 for r,s in zip(rows,lines,strict=True):
  y=int(r['id'][2:],16)
  assert r['refs'] and b[y:].split(b'\0')[0]==r['jp'].encode('cp932')
  assert s and s.isascii() and s.isprintable()
  yield r,s
def render(s,limit):
 for size in [13,12,11,10]:
  font=ImageFont.truetype('arialbd.ttf',size)
  x,y,w,h=font.getbbox(s,anchor='ls')
  width=(w-x+7)//8*8
  if width<=limit and h-y<=14:break
 assert width<=limit and h-y<=14,(s,width)
 im=Image.new('L',(width,14))
 ImageDraw.Draw(im).text((-x,min(14-h,max(-y,11))),s,font=font,anchor='ls',fill=255)
 return bytes([width//8])+im.point(lambda x:255 if x>=100 else 0,'1').tobytes()
def renderer(b,i):
 base=0x6980 if i==3 else 0x9fc0
 def put(off,words):
  a=base+off
  b[a:a+len(words)*2]=struct.pack('>'+'H'*len(words),*words)
 # Return to the epilogue at +0x132 after expanding the final group.
 pal=0x6978 if i==3 else 0x9fb8
 assert b[pal:pal+4]==u(0x84b1)
 b[pal:pal+4]=u(0xffff)
 # r14 points into low RAM. First byte counts eight-pixel groups per row.
 put(0x1c,[0x6ce4,0x6ccc]+[9]*8) # mov.b @r14+,r12 / extu.b
 put(0x36,[0xeb08])
 # r6 is the VDP1 destination. Each packed byte indexes a longword of eight nibbles.
 # 0x86..0x8c count=14*r12; 0x8c PC-relative table; loop at 0x8e.
 put(0x86,[0xe20e,0x02c7,0x021a,0xd30a,0x60e4,0x600c,0x4008,0x013e,
           0x2612,0x4210,0x8ff8,0x7604,0xa048,0x0009])
 # literal for mov.l at +8c is at +b8
 put(0xb8,[0x2020,0x0000])
 if i==3:
  # gallery center = 160 - groups*4
  b[0x25f4:0x2610]=struct.pack('>14H',0x6400,0x644c,0x4408,0x4400,*([9]*10))
def make():
 f='DATA/KANJI1.DAT'
 dat=bytearray((SRC/f).read_bytes())
 dat[:1024]=b''.join(u(sum(15<<(4*j) for j in range(8) if v>>j&1)) for v in range(256))
 p=1024;changes={f:dat};report={}
 for i in (3,4):
  name=f'{i}.BIN'
  b=bytearray((SRC/name).read_bytes())
  changes[name]=b
  renderer(b,i)
  for r,s in records(i,bytes(b)):
   data=render(s,272 if i==4 else 248)
   for x in r['refs']:
    assert b[x:x+4]==u(0x605b000+int(r['id'][2:],16))
    b[x:x+4]=u(0x20200000+p)
   report[r['id']]=dict(en=s,sha=r['sha'],refs=r['refs'],offset=p,width=data[0]*8)
   dat[p:p+len(data)]=data;p+=len(data)
 assert p<=429828
 print(len(report),p,max(report.values(),key=lambda r:r['width']))
 return changes,report
if __name__=='__main__':make()
