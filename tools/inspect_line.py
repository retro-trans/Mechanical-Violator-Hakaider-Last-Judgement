from textpatch import *
import argparse
def lookup(key):
 report=read(Path('docs/coverage.json'))
 for rid,r in report['records'].items():
  if key!=rid and key.lower() not in r['en'].lower():continue
  refs=r['refs']
  print(rid,r['en'],r['width'],'px',hex(0x20200000+r['offset']),[hex(x+0x605b000) for x in refs])
  if rid==key:
   disc=read(Path('docs/disc.json'))
   with next(Path('work/output').glob('*1).bin')).open('rb') as f:
    def get(name,x,n):
     p=disc[name][0]+x//2048
     f.seek(p*2352)
     b=f.read(3*2352)
     return b''.join(b[j+16:j+2064] for j in range(0,len(b),2352))[x%2048:x%2048+n]
    for ref in refs:
     assert get(rid[0]+'.BIN',ref,4)==u(0x20200000+r['offset'])
    data=render(r['en'],272 if rid[0]=='4' else 248)
    assert get('DATA/KANJI1.DAT',r['offset'],len(data))==data
    print('verified rebuilt pointer and pixels')
    if rid.startswith('4:'):
     print('For debug preview only, at a paused adventure page before the next page loads, substitute this value into a known text pointer slot:',u(0x20200000+r['offset']).hex())
if __name__=='__main__': lookup(sys.argv[1])
