from preview import *
from PIL import ImageFont
places=['Wire Jungle|Junk Shop','Bam Blast|Gun Shop','Senate TV','Relish Fresh|Restaurant','Monument','Hard & Dead|Bar','Trash Can','Candle|Fortune Teller','Bam Blast|Entrance','Garden Ruins','Enormous Bldg.|Ruins','Sewer Entrance','Warehouse','Diamond House','Hangar 1F','Hangar B1','Hangar B2','Hangar B3','Control Center']
def stamp(a,s,x,y,c,size=13,limit=107):
 for n in range(size,6,-1):
  f=ImageFont.truetype('arialbd.ttf',n)
  l,t,r,b=f.getbbox(s)
  if r-l<=limit:break
 assert r-l<=limit and b-t<=size
 mask=Image.new('L',a.shape[:2][::-1])
 ImageDraw.Draw(mask).text((x-(r-l)//2-l,y-(b-t)//2-t),s,font=f,fill=255)
 a[np.asarray(mask)>=100]=c
def more():
 from PIL import ImageFont
 fs=files();result={}
 for j in [0,127,309,380,396,397]:
  src=fs[j].read_bytes();b=bytearray(src)
  if j==0:
   for k,s in enumerate(places):
    a=np.frombuffer(b,'u1',offset=1254+k*4614+518,count=4096).reshape(32,128)
    a[4:28,9:-9]=a[4,9:-9]
    for idx,part in enumerate(s.split('|')):stamp(a,part,64,16 if '|' not in s else 10+idx*12,62,12)
  elif j in (127,309):
   a=np.frombuffer(b,'u1',offset=6).reshape(224,320,4)
   a[:]=[128,0,0,0]
   stamp(a,'Diamond House Exit' if j==127 else 'Ramjet Hangar Exit',160,112,[128,240,240,240],18,300)
  elif j==380:
   a=np.zeros((32,240),'u1')
   stamp(a,'© Toei / Toei Video / Ishimori Pro',120,8,14,13,238)
   stamp(a,'© Toei Video / SEGA / Tohokushinsha  1996',120,24,14,13,238)
   b[38:]=(a[:,::2]*16+a[:,1::2]).tobytes()
  elif j==396:
   a=np.frombuffer(b,'u1',offset=518).reshape(32,240);a.fill(0)
   stamp(a,'L A S T   J U D G E M E N T',120,16,14,19,235)
  else:
   a=np.frombuffer(b,'u1',offset=518).reshape(224,320)
   pal=np.frombuffer(b,'>u2',offset=6,count=256)
   white=int(np.argmax(sum((pal>>i)&31 for i in (0,5,10))))
   a[84:115,75:250]=1;a[186:218,32:289]=1
   stamp(a,'LAST JUDGEMENT',163,99,white,16,170)
   stamp(a,'© Toei / Toei Video / Ishimori Pro',160,194,white,12,248)
   stamp(a,'© Toei Video / SEGA / Tohokushinsha  1996',160,210,white,12,248)
  assert len(b)==len(src)
  result[fs[j].relative_to('work/source').as_posix()]=b
 return result
if __name__=='__main__':
 g=more();print(list(g))
 if '--write' in sys.argv:
  b=next(iter(g.values()))
  sheet([b[1254+j*4614:][:4614] for j in range(19)]+list(g.values())[1:]).save('work/source/extra.png')
