from textpatch import *
from graphics import graphics
import shutil,subprocess,os
out=Path('work/output')
version='0.1.6'
edc=[];fw=[];bw=[0]*256
for i in range(256):
 x=i
 for _ in range(8):x=(x>>1)^(0xd8018001 if x&1 else 0)
 edc.append(x)
 v=i*2^(0x11d if i&128 else 0);fw.append(v);bw[i^v]=i
def sector(b):
 assert b[15]==1
 c=0
 for v in b[:2064]:c=c>>8^edc[(c^v)&255]
 b[2064:2068]=struct.pack('<I',c)
 for n,m,step,inc,dst in [(86,24,2,86,2076),(52,43,86,88,2248)]:
  for j in range(n):
   k=(j//2)*step+(j&1);a=z=0
   for _ in range(m):
    v=b[12+k];k=(k+inc)%(m*n);z^=v;a=fw[a^v]
   a=bw[fw[a]^z];b[dst+j]=a;b[dst+n+j]=a^z
 return b
slow_sector=sector
if (SRC/'parity.dll').exists():
 import ctypes
 repair=ctypes.CDLL(str((SRC/'parity.dll').resolve())).repair
 repair.argtypes=[ctypes.c_void_p]
 repair.restype=None
 def sector(b):
  assert len(b)==2352 and b[15]==1
  repair((ctypes.c_ubyte*2352).from_buffer(b))
  return b
def digest(b):return hashlib.sha256(b).hexdigest()
def main(write):
 assert __debug__
 changes,report=make()
 changes.update(graphics())
 from extra import more
 changes.update(more())
 from poses import variants
 changes.update(variants())
 from results import results
 changes.update(results())
 movies=read(Path('docs/movies.json'))
 from movie_audit import manifest
 assert set(movies)==set(manifest())
 for name,entry in movies.items():
  data=(SRC/'movies'/(name+'.CPK')).read_bytes()
  assert digest(data)==entry['sha256']
  changes['FILM/'+name+'.CPK']=data
 disc=read(Path('docs/disc.json'))
 raw=bytearray(source.read_bytes())
 assert digest(raw)=='71beef1f9d643e1408173d5d50fc58e64fa1467227838fea76be850ab1eabc2d'
 touched=set()
 for name,b in changes.items():
  l,n,h=disc[name];assert n==len(b)
  assert digest((SRC/name).read_bytes())==h
  for x in range(0,n,2048):
   idx=(l+x//2048)*2352
   old=raw[idx:idx+2352];new=old.copy()
   chunk=b[x:x+2048];new[16:16+len(chunk)]=chunk
   if old==new:continue
   assert idx not in touched and sector(old.copy())==old
   if len(touched)%1024==0:assert slow_sector(new.copy())==sector(new.copy())
   touched.add(idx);raw[idx:idx+2352]=sector(new)
 print('changed',len(changes),len(touched),digest(raw),flush=True)
 if not write:return
 out.mkdir(parents=True,exist_ok=True)
 track=out/source.name;track.write_bytes(raw)
 for f in [*Path('.').glob('*.cue'),*Path('.').glob('*[23]).bin')]:shutil.copyfile(f,out/f.name)
 count=0
 for name,l,n,b in iso(track):
  assert disc[name][:2]==[l,n]
  if name in changes:assert b==changes[name]
  else:assert digest(b)==disc[name][2]
  count+=1
 assert count==len(disc)
 for rid,r in report.items():
  p=r['offset']
  for x in r['refs']:assert changes[rid[0]+'.BIN'][x:x+4]==u(0x20200000+p)
  data=render(r['en'],272 if rid[0]=='4' else 248)
  assert changes['DATA/KANJI1.DAT'][p:p+len(data)]==data
 patch=out/f'Hakaider-EN-{version}.xdelta'
 exe=os.environ.get('XDELTA','work/emulator/xdelta3.exe')
 test=SRC/'verify.track'
 for mode,inp,dest in [('-e',track,patch),('-d',patch,test)]:
  subprocess.run([exe,'-f',mode]+(['-9','-B','67108864','-W','16777216'] if mode=='-e' else [])+['-s',source,inp,dest],check=True)
 assert test.read_bytes()==raw
 test.unlink()
 Path('docs/coverage.json').write_text(json.dumps(dict(version=version,sha256=digest(raw),patch=digest(patch.read_bytes()),records=report,assets=[f for f in changes if f.endswith('.DG2')],sprites=list(results()),movies=list(movies),sectors=len(touched)),indent=1))
 print('verified',count,patch)
if __name__=='__main__':main('--write' in sys.argv)
