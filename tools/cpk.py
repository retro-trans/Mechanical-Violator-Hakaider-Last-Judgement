"""Direct Sega FILM/Cinepak editing. Keep the original audio packets, stream clocks and strip geometry."""
from speech import samples
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import struct,sys,json,functools
import numpy as np
src=Path('work/source/FILM')
dest=Path('work/source/movies')
def word(x):return struct.pack('>H',x)
def block(kind,p):
 p+=bytes(-len(p)%4)
 return word(kind)+word(len(p)+4)+p
def decode_book(chunk,table):
 kind,n=struct.unpack_from('>HH',chunk)
 assert kind in (0x2000,0x2100)
 i=4;updates={}
 for j in range(256):
  if kind==0x2100:
   if not j%32:
    if i+4>n:break
    mask=int.from_bytes(chunk[i:i+4],'big');i+=4
   if not mask&(1<<(31-j%32)):continue
  if i+6>n:break
  table[j]=updates[j]=chunk[i:i+6];i+=6
 assert n-i<4,(kind,n,i)
 return updates
def encode_book(updates,full):
 if full:return block(0x2000,b''.join(updates.get(j,bytes(6)) for j in range(max(updates,default=-1)+1)))
 data=bytearray()
 for base in range(0,max(updates,default=-1)+1,32):
  keys=[j for j in range(base,base+32) if j in updates]
  data+=struct.pack('>I',sum(1<<(31-j%32) for j in keys))
  for j in keys:data+=updates[j]
 return block(0x2100,data)
def vectors(c,count):
 kind=int.from_bytes(c[:2],'big')
 if kind==0x3200:return [c[i:i+1] for i in range(4,count+4)]
 assert kind in (0x3000,0x3100)
 pos=4;bit=0;out=[]
 for i in range(count):
  if kind==0x3100:
   if not bit:
    flags=int.from_bytes(c[pos:pos+4],'big');pos+=4;bit=1<<31
   use=flags&bit;bit>>=1
   if not use:out.append(b'');continue
  if not bit:
   flags=int.from_bytes(c[pos:pos+4],'big');pos+=4;bit=1<<31
  n=4 if flags&bit else 1;bit>>=1
  out.append(c[pos:pos+n]);pos+=n
 assert pos<=len(c) and len(c)-pos<=7,(kind,count,pos,len(c))
 return out
def encode_vec(items,key):
 data=bytearray();bit=0
 for item in items:
  if not key:
   if not bit:
    off=len(data);data+=bytes(4);bit=1<<31;flags=0
   if item:flags|=bit
   bit>>=1
   if not bit:struct.pack_into('>I',data,off,flags)
   if not item:continue
  if not bit:
   off=len(data);data+=bytes(4);bit=1<<31;flags=0
  if len(item)==4:flags|=bit
  bit>>=1
  if not bit:struct.pack_into('>I',data,off,flags)
  data+=item
 if bit:struct.pack_into('>I',data,off,flags)
 return block(0x3000 if key else 0x3100,data)
def strip(header,content):
 return header[:2]+word(len(content)+12)+header[4:12]+content
def frame(header,parts):
 return header[:1]+(len(parts)+4).to_bytes(3,'big')+header[4:12]+parts
def binary(im):
 a=(np.asarray(im)>94).astype('u1')
 h,w=a.shape
 q=a.reshape(h//4,2,2,w//4,2,2).transpose(0,3,1,4,2,5).reshape(-1,4,4)
 return (q@np.array([8,4,2,1],dtype='u1'))
ink=[bytes([248 if j&m else 4 for m in [8,4,2,1]]+[0,0]) for j in range(16)]
@functools.lru_cache(None)
def caption(w,s,height=28):
 im=Image.new('L',(w,height))
 lines=s.split('\n');assert len(lines)<=2
 d=ImageDraw.Draw(im)
 if height==108:
  for y in (3,42):d.line((10,y,w-10,y),fill=255)
 for i,line in enumerate(lines):
  font=ImageFont.truetype('arialbd.ttf',12 if w<=240 else 13)
  box=font.getbbox(line)
  assert box[2]-box[0]<=w-6,(w,s)
  d.text((w//2,11+(9 if height==108 else (height-28)//2)+i*13+(6 if len(lines)==1 else 0)),line,anchor='ms',font=font,fill=255)
 return binary(im)
terminal=json.loads(Path('work/translation/en/terminal.en.json').read_text())
def layout(name,idx,title):
 if name=='KARI':return 180,title
 if name=='CG25' and 938<=idx<990:
  assert not title
  return 108,terminal[name]
 return (40 if name=='DEMO1' else 28),title
class Captions:
 def __init__(self,cues,name):
  self.name=name
  self.cues=cues;self.last=None;self.restore=[];self.books=[[bytes(6)]*256 for _ in range(3)]
  self.hits=set()
 def __call__(self,b,t,idx):
  w,h,n=struct.unpack_from('>HHH',b,4)
  title=''
  for j,(a,z,s) in enumerate(self.cues):
   if a<=t<z:title=s;self.hits.add(j);break
  height,title=layout(self.name,idx,title)
  key=b[0]==0;redraw=key or title!=self.last;self.last=title
  if self.name=='KARI':
   assert n==1 and title and (key or not redraw)
   if not key:return frame(b,strip(b[12:24],block(0x2100,b'')+block(0x2300,b'')+encode_vec([b'']*(w*h//16),False)))
   items=[tile.tobytes() if tile.any() else bytes(1) for tile in caption(w,title,height)]
   books=block(0x2000,b''.join(ink))+block(0x2200,ink[0])
   return frame(b,strip(b[12:24],books+encode_vec(items,True)))
  p=12
  for i in range(n):
   end=p+int.from_bytes(b[p+2:p+4],'big')
   if key and i:self.books[i]=self.books[i-1].copy()
   table=self.books[i]
   q=p+12;u=q+int.from_bytes(b[q+2:q+4],'big')
   updates=decode_book(b[q:u],table)
   if i<n-1:p=end
  assert end==len(b)
  v=u+int.from_bytes(b[u+2:u+4],'big')
  rows=int.from_bytes(b[p+8:p+10],'big')//4
  items=vectors(b[v:],rows*(w//4))
  assert rows>=height//4
  band=height//4*(w//4)
  del items[-band:]
  if not key:updates.update((j,table[j]) for j in self.restore)
  self.restore=[]
  if redraw:
   # Pick 16 consecutive V4 entries with the fewest references outside the subtitle band.
   freq=np.bincount(np.frombuffer(b''.join(x for x in items if len(x)==4),'u1'),minlength=256)
   first=int(np.convolve(freq,np.ones(16,dtype=int),'valid').argmin())
   self.restore=list(range(first,first+16))
   updates.update(zip(self.restore,ink))
   if freq[first:first+16].sum():
    raw=np.frombuffer(b''.join(table),'u1').reshape(256,6).astype('i')
    raw[:,4:]=(raw[:,4:]+128)%256-128
    lut=bytearray(range(256))
    for j in self.restore:
     if not freq[j]:continue
     dist=((raw-raw[j])**2).sum(1);dist[self.restore]=10**9
     lut[j]=int(dist.argmin())
    items=[x.translate(lut) if len(x)==4 else x for x in items]
   a=(caption(w,title,height)+first).tobytes()
   items.extend(a[j:j+4] for j in range(0,len(a),4))
  else:items.extend([b'']*band)
  book=encode_book(updates,b[q]==0x20)
  content=book+b[u:v]+encode_vec(items,key)
  return frame(b,b[12:p]+strip(b[p:q],content))
def repack(b,fn):
 base=int.from_bytes(b[4:8],'big');rate=int.from_bytes(b[56:60],'big')
 out=bytearray(b[:base]);idx=0;peak=0;lag=0
 for j,(x,l,t,d) in enumerate(samples(b)):
  data=b[x:x+l]
  if t!=0xffffffff:
   data=fn(data,(t&0x7fffffff)/rate,idx);idx+=1;peak=max(peak,len(data))
  assert len(data)%4==0
  struct.pack_into('>II',out,64+16*j,len(out)-base,len(data))
  out.extend(data);lag=max(lag,len(out)-x-l)
 print(idx,'frames, peak',peak,'max lead',lag,'space left',len(b)-len(out),flush=True)
 assert len(out)<=len(b)
 out.extend(bytes(len(b)-len(out)))
 return out
def generate(name,cues,write):
 print(name,len(cues),flush=True)
 b=(src/(name+'.CPK')).read_bytes()
 fn=Captions(cues,name);result=repack(b,fn)
 assert len(fn.hits)==len(cues)
 if write:
  dest.mkdir(exist_ok=True)
  (dest/(name+'.CPK')).write_bytes(result)
if __name__=='__main__':
 for f in sorted(Path('work/translation/en').glob('movies*.en.json')):
  for name,cues in json.loads(f.read_text('utf8')).items():
   if cues and (name in sys.argv or '--all' in sys.argv):generate(name,cues,'--write' in sys.argv)
