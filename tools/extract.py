from disc import *
import collections,re
for i in [3,4]:
 b=Path(f'work/source/{i}.BIN').read_bytes()
 d=collections.defaultdict(list)
 for x in range(0,len(b)-3,4):
  y=int.from_bytes(b[x:x+4],'big')-0x605b000
  if not 0<y<len(b):continue
  t=b[y:].split(b'\0')[0]
  if re.fullmatch(rb'(?:[\x81-\x9f\xe0-\xea][\x40-\xfc])+',t):d[y].append(x)
 a=sorted(d)
 def st(y):return b[y:].split(b'\0')[0].decode('cp932','replace')

 rows=[dict(id=f'{i}:{y:05x}',jp=st(y),refs=d[y],sha=hashlib.sha256(st(y).encode('cp932')).hexdigest()) for y in a]
 print(len(rows),rows[-1])
 if '--write' in sys.argv:Path(f'work/source/{i}.json').write_text(json.dumps(rows,ensure_ascii=False,indent=1),'utf8')
