from dg import *
def pieces():
 for name in ('RANK.1ST','RANK.2ND'):
  b=Path('work/source/DATA',name).read_bytes()
  for j in range(16,min(0xa60,struct.unpack_from('>I',b,24)[0] if name.endswith('1ST') else 0xa60),16):
   flags,w,h,off,n=struct.unpack_from('>IHHII',b,j)
   if w*h==0 or w>640 or h>480:continue
   if name.endswith('1ST'):n=struct.unpack_from('>I',b,j+24)[0]-off if j<0x650 else len(b)-off
   if n>=2*w*h:im=decode(b'DC'+struct.pack('>HH',w,h)+b[off:off+w*h*2])
   else:
    px=np.frombuffer(b,'u1',offset=off,count=min(n,w*h))
    if n<w*h:px=np.stack((px>>4,px&15),axis=1).flatten()
    if len(px)<w*h:continue
    im=Image.fromarray((px[:w*h].reshape(h,w).astype('f')*(255/max(1,px.max()))).astype('u1'))
   yield name+str(j//16),im
 yield 'bg',decode(Path('work/source/DATA/BG002.ATT').read_bytes())
if __name__=='__main__':
 a=Image.new('RGB',(1000,3000));x=y=h=0
 for name,im in pieces():
  if x+im.width>1000:x=0;y+=h+2;h=0
  a.paste(im,(x,y));h=max(h,im.height);x+=im.width+2
 print(name,y+h)
 if '--write' in sys.argv:a.crop((0,0,1000,y+h)).save('work/source/rank.png')
