from cpk import *
import av,hashlib,bisect
from credits import spec
def manifest():
 result={}
 for f in sorted(Path('work/translation/en').glob('movies*.en.json')):
  for name,cues in json.loads(f.read_text('utf8')).items():
   if not cues:continue
   assert name not in result
   last=0
   for a,z,s in cues:
    assert last<=a<z and s.strip(),(name,a,z,last)
    last=z
   result[name]=cues
 result.update(STAFF=[],ED2PRJ_0=[])
 return result
def verify(name,cues):
 fn=name+'.CPK'
 b=(src/fn).read_bytes();out=(dest/fn).read_bytes()
 assert len(out)==len(b) and b[:64]==out[:64]
 frames=0;audio_bytes=0;hits=set();peak=0
 for (x,l,t,d),(y,m,r,h) in zip(samples(b),samples(out),strict=True):
  assert d==h and t&0x7fffffff==r&0x7fffffff and y+m<=len(out)
  if t==0xffffffff:
   assert t==r and l==m and out[y:y+m]==b[x:x+l]
   audio_bytes+=m
  else:
   assert out[y+4:y+12]==b[x+4:x+12] and m==8+int.from_bytes(out[y+1:y+4],'big')
   peak=max(peak,m);frames+=1
 count=0;stats=[];last=None
 with av.open(str(dest/fn)) as movie:
  for i,f in enumerate(movie.decode(video=0)):
   count+=1
   if not cues:
    k=bisect.bisect_right(spec['STAFF_frames'],i)-1 if name=='STAFF' else i
    px=bytes(f.planes[0]);finger=hashlib.sha256(px).hexdigest()
    if k==last:assert stats[-1]==finger,(name,i)
    else:stats.append(finger);last=k
    continue
   title=''
   for j,(a,z,s) in enumerate(cues):
    if a<=f.time<z:title=s;hits.add(j);break
   height,title=layout(name,i,title)
   actual=np.frombuffer(f.planes[0],'u1').reshape(-1,f.planes[0].line_size)[f.height-height:f.height,:3*f.width:3]
   expected=caption(f.width,title,height)
   q=np.stack([expected>>k&1 for k in (3,2,1,0)],axis=2).reshape(height//4,-1,2,2,2,2).transpose(0,2,4,1,3,5).reshape(height,-1)
   assert np.array_equal(actual>124,q),(name,i,f.time,actual.min(),actual.max(),np.sum((actual>124)!=q))
 assert len(hits)==len(cues) and count==frames
 if not cues:assert len(set(stats))==17
 print(fn,count,len(cues),audio_bytes,flush=True)
 return dict(frames=count,cues=len(cues),audio_bytes=audio_bytes,peak=peak,sha256=hashlib.sha256(out).hexdigest(),cards=len(stats))
if __name__=='__main__':
 import bisect
 d={name:verify(name,cues) for name,cues in manifest().items() if name in sys.argv or '--all' in sys.argv}
 if '--write' in sys.argv and '--all' in sys.argv:Path('docs/movies.json').write_text(json.dumps(d,indent=1))
