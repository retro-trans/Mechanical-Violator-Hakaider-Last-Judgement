import av,sys
from pathlib import Path
from PIL import Image
for f in sys.argv[1:]:
 if f.startswith('-'):continue
 p=av.open('work/source/FILM/'+f+'.CPK')
 hits=[]
 for i,fr in enumerate(p.decode(video=0)):
  if f=='ED2PRJ_0' or i%110==45:hits.append(fr.to_image())
 print(f,len(hits),hits[0].size)
 if '--write' in sys.argv:
  for k in range(0,len(hits),9):
   sheet=Image.new('RGB',(960,672))
   for j,im in enumerate(hits[k:k+9]):sheet.paste(im,(320*(j%3),224*(j//3)))
   sheet.save(f'work/source/{f}{k}.png')
