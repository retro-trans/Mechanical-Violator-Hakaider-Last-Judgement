import av,sys,json
from pathlib import Path
from PIL import Image,ImageDraw
def view():
 files=sorted(Path('work/source/movies').glob('*.CPK'))
 screens=0
 for f in files:
  with av.open(str(f)) as v:
   for i,fr in enumerate(v.decode(video=0)):
    if i%150==55:screens+=1
 print(len(files),screens)
if __name__=='__main__':
 if '--write' not in sys.argv:view()
 else:
  for f in sorted(Path('work/source/movies').glob('*.CPK')):
   a=Image.new('RGB',(960,2300));j=0
   with av.open(str(f)) as v:
    for i,fr in enumerate(v.decode(video=0)):
     if i%150!=55:continue
     im=fr.to_image();im.thumbnail((240,180));a.paste(im,(j%4*240,j//4*180));j+=1
   if j:a.crop((0,0,960,180*((j+3)//4))).save(f.with_suffix('.check.png'))
