import av,sys
silent='--silent' in sys.argv
prefix='work/source/'+('silent' if silent else 'film')
write='--write' in sys.argv
from PIL import Image,ImageDraw
from pathlib import Path
p=Path('work/source/FILM')
j=0
for movie in sorted(p.glob('*.CPK')):
 if bool(movie.open('rb').read(38)[37])==silent or movie.stem in ('STAFF','ED2PRJ_0'):continue
 for i,f in enumerate(av.open(str(movie)).decode(video=0)):
  if silent and i:break
  if (i!=0 if silent else i%92!=30):continue
  if not j%100:a=Image.new('RGB',(1100,1000))
  im=f.to_image();im.thumbnail((110,84));x=j%10*110;y=(j%100)//10*100
  a.paste(im,(x,y));ImageDraw.Draw(a).text((x,y+84),movie.stem+' '+str(i));j+=1
  if not j%100:write and a.save(prefix+str(j//100-1)+'.png')
write and a.save(prefix+str(j//100)+'.png');print(j)
