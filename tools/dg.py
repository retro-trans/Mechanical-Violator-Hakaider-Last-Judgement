from pathlib import Path
import numpy as np,struct,sys
from PIL import Image,ImageDraw
def decode(b):
 kind,w,h=struct.unpack_from('>2sHH',b)
 if kind==b'PP': px=np.frombuffer(b,'u1',offset=518)
 elif kind==b'pp':
  t=np.frombuffer(b,'u1',offset=38); px=np.stack((t>>4,t&15),axis=1).flatten()
 elif kind==b'DC':px=np.frombuffer(b,'>u2',offset=6)
 elif kind==b'FC':
  return Image.fromarray(np.frombuffer(b,'u1',offset=6).reshape(h,w,4)[:,:,3:0:-1])
 else: raise ValueError(kind)
 if kind!=b'DC': px=np.frombuffer(b,'>u2',offset=6,count=256 if kind==b'PP' else 16)[px]
 return Image.fromarray(np.stack([((px[:w*h].reshape(h,w)>>k)&31)*8 for k in (0,5,10)],axis=2).astype('uint8'))
if __name__=='__main__':
 files=sorted(Path('work/source/DATA').glob('*.DG2'))
 sheet=Image.new('RGB',(1100,100*((len(files)+9)//10)))
 for j,f in enumerate(files):
  try:im=decode(f.read_bytes())
  except Exception as e: print(j,f.name,e);continue
  im.thumbnail((108,78));x=j%10*110;y=j//10*100
  sheet.paste(im,(x,y));ImageDraw.Draw(sheet).text((x,y+79),f'{j} {f.stem}')
 print(len(files),files[0])
 if '--write' in sys.argv:
  for y in range(0,sheet.height,1000):sheet.crop((0,y,1100,y+1000)).save(f'work/source/dg{y//1000}.png')
