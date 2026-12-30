from dg import *
def sheet(data):
 images=[decode(b) for b in data]
 result=Image.new('RGB',(960,sum(max(x.height for x in images[i:i+3]) for i in range(0,len(images),3))))
 y=0
 for i in range(0,len(images),3):
  for j,x in enumerate(images[i:i+3]):result.paste(x,(j*320,y))
  y+=max(x.height for x in images[i:i+3])
 return result
def files():
 return sorted(Path('work/source/DATA').glob('*.DG2'))+sorted(Path('work/source').rglob('TITLE*.DG2'))
if __name__=='__main__':
 a=files()
 for j in (list(range(364,376)),list(range(410,424))+[139,140,141,143,144,145,183,185,186]+list(range(286,306))+[236,240,246,248,311,321]):
  r=sheet([a[k].read_bytes() for k in j]);print(r.size)
  if '--write' in sys.argv:r.save(f'work/source/s{j[0]}.png')
