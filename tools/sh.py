from pathlib import Path
from capstone import *
import sys
i=int(sys.argv[1])
b=Path(f'work/source/{i}.BIN').read_bytes()
base=0x605b000 if i else 0x6003000
cs=Cs(CS_ARCH_SH,CS_MODE_SH2|CS_MODE_BIG_ENDIAN)
for off in sys.argv[2:]:
 a,n=[int(x,16) for x in off.split('+')]
 for x in range(a,a+n,2):
  w=int.from_bytes(b[x:x+2],'big')
  ins=next(cs.disasm(b[x:x+2],base+x),None)
  if not ins:continue
  s=ins.op_str
  if w>>12 in [9,13]:
   z=4 if w>>12==13 else 2
   j=(x+4)//z*z+(w&255)*z
   s=f'{b[j:j+z].hex()},r{w>>8&15}'
  print(f'{x:04x}',ins.mnemonic,s)
