from preview import *
from PIL import ImageFont
import json
names={}
def add(i,s):
 for j,t in enumerate(s.split('|'),i):
  if t:names[j]=t
add(30,'System RAM|System RAM|Cartridge RAM|Cartridge RAM')
add(122,'Area|Stages Clear|No Data|No Data')
add(139,'Out of ammo?|Shoot off screen!|Your gun will reload.||Press START to switch weapons.|Shoot when the sight turns red.|The lock-on sight detects enemies.')
add(157,'EVG05 / Heavy troopers storm in')
add(166,'EVG14 / Crystal in disguise')
add(183,'Aim at the center of the target.||Shoot off screen to finish.|Is this OK?')
add(204,"Pendant|Karen's Photo")
add(210,'Antimatter Capsule')
add(215,'Hospital mini-game|Bar mini-game|Armory mini-game|Ruins mini-game|Test')
add(220,'Fire|Reload|Weapon|Sight Speed 1|Sight Speed 2|OK|Cancel|Press START to confirm.|Button|OK 1|OK 2')
add(231,'Town Entrance|Cemetery|Underworld|Colosseum Gate|Colosseum|Senate HQ|Hospital|Ruins|Bar Ruins|Control Center|Armory A|Barricade||Main Gate|Heavy Armory|Anthill|Sewer|Lake|Colosseum 1|Colosseum 2|Senate Hall 1|Senate Hall 2|Throne|City|Hangar|Colosseum Gate')
add(260,'Ant Gray|Aquamarine|Bijinder|Crystal|Diamond|Flint|Garnet|Hakaider|Jasper|Trooper A|Trooper B|Michael|Peridot|Lapis Lazuli|Ruby|Sapphire|Turquoise')
add(286,'Wire Jungle|Bam Blast|Relish Fresh|Senate Broadcast Screen|Monument|Hard & Dead|Trash Can|Candle|Armory|Cemetery|Control Center|Jesus Town Hospital|Base|Aircraft Hangar|Colosseum Entrance|Sewers|Diamond House|Warehouse|Jesus Town|Enormous Building Ruins')
add(310,'Accuracy|Kill Rate|Total')
add(321,'Misfires')
add(401,'Overwrite this save?')
titles='Assault|VS Silver Horse|Heavy Trooper Hangar|VS Ant Gray|The Underworld|VS Pink Hippopotamus|VS Michael|VS Hyper Michael|Reunion|VS Waruder|The Senate|The Final Door|The Throne Room'
add(383,titles);add(410,titles)
def update(j,b):
 kind,w,h=struct.unpack_from('>2sHH',b)
 off={b'PP':518,b'pp':38,b'DC':6}[kind]
 a=np.frombuffer(b,'>u2' if off==6 else 'u1',offset=off).copy()
 if off==38:a=np.stack((a>>4,a&15),axis=1).flatten()
 a=a.reshape(h,w)
 def label(s,color,x=w//2,y=h//2,size=14,limit=w-2,outline=None):
  for n in range(size,5,-1):
   f=ImageFont.truetype('arialbd.ttf',n)
   x0,y0,x1,y1=f.getbbox(s)
   if y1-y0<=h-2 and x1-x0<=limit:break
  assert x1-x0<=limit and y-(y1-y0)//2>=0 and y+(y1-y0+1)//2<=h,(j,s)
  im=Image.new('L',(w,h));d=ImageDraw.Draw(im)
  for stroke,col in ([(1,outline)] if outline!=None else [])+[(0,color)]:
   im.paste(0,(0,0,w,h))
   d.text((x-(x1-x0)//2-x0,y-(y1-y0)//2-y0),s,font=f,fill=255,stroke_width=stroke)
   a[np.array(im)>=105]=col
 t=names.get(j)
 if j in range(30,34):
  a[26:70,5:-5]=np.tile(a[16:27,5:-5],(4,1))
  label(t,1 if j%2==0 else 4,size=16,limit=86)
 elif j in range(260,277):
  a[5:19,5:-5]=a[4,5:-5]
  label(t,62,size=12,limit=70)
 elif j in range(286,306):a.fill(int(np.bincount(a.flatten()).argmax()));label(t,{304:1,305:0}.get(j,255),size=16)
 elif 383<=j<=395 or 410<=j<=422:
  a.fill(15);label(t,0 if j<410 else 1,size=23)
 elif j in [139,140,141,143,144,145]:
  a[6:-6,7:-7]=0
  pal=np.frombuffer(b,'>u2',offset=6,count=16)
  red=int(np.argmin([abs(int(x)-0x801f) for x in pal]))
  label(t,1,size=16,limit=194,outline=red)
 elif j==401:a[2:-2,2:-2]=14;label(t,15,size=16)
 elif j==321:a.fill(0);label(t,15,outline=14,size=15,limit=60)
 elif j==204:a[:18,:]=38;a[:28,125:]=38;label(t,1,y=9)
 elif j in [157,166,205,210,215,216,217,218,219]:
  a.fill(int(np.bincount(a.flatten()).argmax()))
  label(t,{157:255,205:255,210:255,219:15}.get(j,1),size=15)
 elif off==38:
  a.fill(0);label(t,2,outline=8,size=14 if h==16 else 19,limit=w-4)
 else:
  a.fill(0x8000)
  def line(s,y,x=160,limit=302):label(s,0x801f,x,y,14,limit)
  def group(y,*ss):
   for i,s in enumerate(ss):line(s,y+i*18)
  if j<=370 and j!=367:
   group(177,'Hold L or R and press RESET to open','the Saturn memory manager.')
  if j in (364,365):
   ram='System' if j==364 else 'Cartridge'
   group(29,ram+' RAM is not initialized.','Open the Saturn memory manager','and erase all data on this device','to initialize it.')
  if j in (366,368,369,370):
   ram='system RAM' if j==369 else 'cartridge RAM'
   if j==366:group(10,'Memory full. To save a new game,','you must first delete an existing save.')
   if j==370:group(12,'Save failed. Please try again.')
   group(61,'You need 7 free blocks to save.','Use the Saturn memory manager to','delete other saves or copy them to',ram+', then restart the game.')

  if j==367:
   group(45,"You won't be able to save your game.",'Start anyway?')
   line('Yes',159,75);line('No',159,242)
  if j==371:
   line('Choose a backup device.',46);line('System RAM',116);line('Cartridge RAM',171)
  if j==372:
   group(41,'This save cannot be loaded.','Delete HKDR_SS_001, then restart.');group(177,'Hold L or R and press RESET to open','the Saturn memory manager.')
  if j==373:line('Could not load the save data.',112)
  if j==374:group(100,'Save failed.','Please try again.')
  if j==375:group(12,'Saving... Do not turn off the power.','You could lose your save data.')
 if off==38:a=a[:,::2]*16+a[:,1::2]
 result=b[:off]+a.tobytes()
 assert len(result)==len(b)
 return result
def graphics():
 fs=files()
 return {fs[j].relative_to('work/source').as_posix():update(j,fs[j].read_bytes()) for j in sorted(set(names)|set(range(364,376)))}
if __name__=='__main__':
 g=graphics();print(len(g),list(g)[:5])
 if '--write' in sys.argv:
  for i in range(0,len(g),30):sheet(list(g.values())[i:i+30]).save(f'work/source/ui{i}.png')
