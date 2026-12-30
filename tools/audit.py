from textpatch import *
from collections import Counter
def check():
 m=read(Path('docs/coverage.json'))
 src=read(Path('docs/disc.json'))
 files={}
 for name in ['3.BIN','4.BIN','DATA/KANJI1.DAT']:
  l,n,h=src[name]
  with next(Path('work/output').glob('*1).bin')).open('rb') as f:
   f.seek(l*2352)
   b=f.read(((n+2047)//2048)*2352)
   files[name]=b''.join(b[x+16:x+2064] for x in range(0,len(b),2352))[:n]
 font=files['DATA/KANJI1.DAT']
 total=0
 for i in (3,4):
  name=f'{i}.BIN'
  orig=(SRC/name).read_bytes();patched=files[name]
  start=0x6980 if i==3 else 0x9fc0
  assert patched[start+0x9e:start+0xa0]==bytes.fromhex('a048')
  assert patched[start+0x132:start+0x134]==bytes.fromhex('7f04')
  controls=bytearray(orig)
  for r,s in records(i,orig):
   rec=m['records'][r['id']]
   assert rec['en']==s and rec['sha']==r['sha']
   pos=rec['offset']
   width=font[pos]*8
   assert width==rec['width'] and 0<width<=272
   assert font[pos:pos+1+14*width//8]==render(s,272 if i==4 else 248)
   for x in r['refs']:
    assert patched[x:x+4]==u(0x20200000+pos)
    controls[x:x+4]=patched[x:x+4];total+=1
  # Original text bytes stay orphaned. All other bytes, including command words, must survive.
  renderer(controls,i)
  assert controls==patched
  for x in range(0,len(orig)-3,4):
   y=int.from_bytes(orig[x:x+4],'big')-0x605b000
   if not (0xca7a<=y<0x14b40 and i==4):continue
   if orig[x:x+4]==patched[x:x+4]:
    data=orig[y:].split(b'\0')[0]
    if data and all(z>=32 for z in data):print('inspect',hex(x),hex(y),len(data))
 print(len(m['records']),'strings',total,'references',len(m['assets']),'graphics')
if __name__=='__main__':check()
