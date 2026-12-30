from pathlib import Path
import hashlib,json,sys
source=next(Path('.').glob('*1).bin'))
def iso(track=source):
 with track.open('rb') as f:
  def read(l,n):
   f.seek(l*2352)
   b=f.read(((n+2047)//2048)*2352)
   return b''.join(b[i+16:i+2064] for i in range(0,len(b),2352))[:n]
  def walk(d,p):
   i=0
   while i<len(d):
    if not d[i]: i+=2048-i%2048;continue
    r=d[i:i+d[i]];i+=len(r)
    if r[33]<2:continue
    name=p+r[33:33+r[32]].decode().split(';')[0].rstrip('.')
    l,n=[int.from_bytes(r[j:j+4],'little') for j in (2,10)]
    if r[25]&2:yield from walk(read(l,n),name+'/')
    else: yield name,l,n,read(l,n)
  yield from walk(read(int.from_bytes(read(16,2048)[158:162],'little'),int.from_bytes(read(16,2048)[166:170],'little')),'')
if __name__=='__main__':
 rows={}
 for name,l,n,b in iso():
  assert len(b)==n
  rows[name]=[l,n,hashlib.sha256(b).hexdigest()]
  if '--write' in sys.argv:
   a=Path('work/source')/name
   assert a.resolve().is_relative_to(Path('work/source').resolve())
   a.parent.mkdir(exist_ok=True,parents=True);a.write_bytes(b)
 print(len(rows),list(rows.items())[:2])
 from collections import Counter
 print(Counter(Path(k).suffix for k in rows))
 print(' '.join(list(rows)[:90]))
 if '--write' in sys.argv:
  Path('docs/disc.json').write_text(json.dumps(rows,indent=1))
