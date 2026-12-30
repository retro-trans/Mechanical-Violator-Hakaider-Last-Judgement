import os,sys,struct,json
from pathlib import Path
import numpy as np
def resample_poly(a,d,r):return np.interp(np.arange(0,len(a),r/d),np.arange(len(a)),a).astype("f")
def samples(b):
 base=int.from_bytes(b[4:8],'big')
 for i in range(int.from_bytes(b[60:64],'big')):
  x,l,t,d=struct.unpack_from('>IIII',b,64+16*i)
  yield base+x,l,t,d
def audio(b):
 rate=int.from_bytes(b[40:42],'big')
 buf=b''.join(b[x:x+l] for x,l,t,d in samples(b) if t==0xffffffff)
 if not buf:return
 return resample_poly(np.frombuffer(buf,'i1').astype('f')/128,16000,rate)
if __name__=='__main__':
 model=None
 for f in sorted(Path('work/source/FILM').glob('*.CPK')):
  if f.open('rb').read(40)[37]==0:continue
  out=Path('work/source')/(f.stem+'.asr.json')
  b=f.read_bytes();a=audio(b)
  print(f.stem,len(a)/16000,round(float(a.std()),3),sum(d for x,l,t,d in samples(b) if t!=0xffffffff)/600)
  if '--write' not in sys.argv or out.exists():continue
  if model is None:
   import site
   for p in Path(site.getsitepackages()[-1]).glob('nvidia/*/bin'):
    os.environ['PATH']=str(p)+os.pathsep+os.environ['PATH']
   from faster_whisper import WhisperModel
   model=WhisperModel(str(next((Path.home()/'.cache/huggingface/hub').glob('models--Systran--faster-whisper-large-v3/snapshots/*'))),device='cuda',compute_type='int8_float16')
  segs,_=model.transcribe(a,language='ja',beam_size=3,condition_on_previous_text=False,word_timestamps=True,vad_filter=True,vad_parameters=dict(min_silence_duration_ms=450))
  rows=[[round(s.start,2),round(s.end,2),s.text,[[w.start,w.end,w.word] for w in s.words]] for s in segs]
  print(len(rows))
  out.write_text(json.dumps(rows,ensure_ascii=False),'utf8')
