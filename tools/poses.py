from preview import *
from PIL import ImageFont
import json
notes={
 'CHCRYS2':('CHCRYS','Crystal is injured','Injured'),
 'CHFRIN2':('CHFRIN','Flint falls on his backside','Falls back'),
 'CHJASP2':('CHJASP','Jasper recoils in fear','Scared'),
 'CHJASP3':('CHJASP','Jasper is shot','Shot'),
 'CHJASP4':('CHJASP','Jasper is near death','Dying'),
 'CHRUBY2':('CHRUBY','Ruby is attacked','Attacked'),
 'CHTORC2':(None,'Turquoise is struck','Struck')}
def variants():
 changes={}
 for name,(clean,action,caption) in notes.items():
  f='DATA/'+name+'.DG2'
  raw=Path('work/source',f).read_bytes()
  _,w,h=struct.unpack_from('>2sHH',raw)
  pal=np.frombuffer(raw,'>u2',count=256,offset=6)
  pixels=np.frombuffer(raw,'u1',offset=518).reshape(h,w).copy()
  if clean:
   orig=Path('work/source/DATA',clean+'.DG2').read_bytes()
   assert orig[:6]==raw[:6]
   # Restore the underlying sprite from the unannotated pose, keeping the variant palette.
   p=np.frombuffer(orig,'>u2',count=256,offset=6)
   def rgb(p):return np.stack([(p.astype(int)>>n)&31 for n in [0,5,10]],axis=1)
   dst=rgb(pal);delta=rgb(p)[:,None]-dst[None,1:]
   lut=(delta**2).sum(2).argmin(1)+1;lut[0]=0
   pixels[:]=lut[np.frombuffer(orig,'u1',offset=518).reshape(h,w)]
  else:
   # CHTORC2 has no clean matching pose. Its notes are isolated palette entry FF.
   mask=pixels==255
   for _ in range(8):
    for axis in [0,1]:
     for shift in [1,-1]:
      nb=np.roll(pixels,shift,axis)
      ok=(pixels==255)&(nb!=255)
      pixels[ok]=nb[ok]
   assert not np.any(pixels==255)
  # Preserve the action indicated by the source without the developer's temporary marker.
  lum=sum(((pal>>n)&31) for n in [0,5,10])
  light=1+int(lum[1:].argmax());dark=1+int(lum[1:].argmin())
  im=Image.new('L',(w,h));d=ImageDraw.Draw(im)
  for n in range(12,7,-1):
   font=ImageFont.truetype('arialbd.ttf',n)
   if font.getlength(caption)<=w-3:break
  assert font.getlength(caption)<=w-3
  d.text((w//2,h-4),caption,font=font,anchor='ms',fill=255,stroke_width=1,stroke_fill=100)
  p=np.array(im);pixels[p>45]=dark;pixels[p>170]=light
  changes[f]=raw[:518]+pixels.tobytes()
 return changes
if __name__=='__main__':
 g=variants();print(list(g))
 if '--write' in sys.argv:
  a=Image.new('RGB',(640,200));x=0
  for b in g.values():
   im=decode(b);a.paste(im,(x,0));x+=im.width+4
  a.save('work/source/poses.png')
