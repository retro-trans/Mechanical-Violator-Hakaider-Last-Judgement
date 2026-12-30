from cpk import *
import av,cv2,bisect
spec=json.loads(Path('work/translation/en/credits.en.json').read_text('utf8'))
@functools.lru_cache(None)
def art(name,focus):
 with av.open(str(src/(name+'.CPK'))) as stream:
  for i,f in enumerate(stream.decode(video=0)):
   if i==(490 if name=='HAK_END1' else 80):break
  image=f.to_image()
 w,h=image.size
 x=int((w*224/h)*focus)-44
 rgb=np.array(image.resize((round(w*224/h),224)).crop((x,0,x+88,224)),dtype='f')
 r,g,b=rgb.transpose(2,0,1)
 # Cinepak reconstructs RGB as Y+2V, Y-U/2-V, Y+2U
 y=(2*r+4*g+b)/7
 u=(b-y)/2;v=(r-y)/2
 y=(4*r+8*g+2*b)/14
 def tiles(a):return a.reshape(112,2,44,2).transpose(0,2,1,3).reshape(-1,4)
 data=np.column_stack([tiles(y),tiles(u).mean(1),tiles(v).mean(1)]).astype('f')
 cv2.setRNGSeed(53)
 _,labels,centers=cv2.kmeans(data,220,None,(3,25,.1),1,cv2.KMEANS_PP_CENTERS)
 ids=labels.astype('u1').reshape(56,2,22,2).transpose(0,2,1,3).reshape(56,22,4)
 return ids,np.rint(centers).astype('i').astype('u1').tobytes()
def page(card):
 name,x,title,*lines=spec['cards'][card]
 ids,book=art(name,x)
 img=Image.new('L',(232,224));d=ImageDraw.Draw(img);d.fontmode="1"
 def line(t,y,size=14,align='mm',x=116,maxw=214,shade=255):
  for n in range(size,8,-1):
   f=ImageFont.truetype('arialbd.ttf',n)
   if f.getlength(t)<=maxw:break
  assert f.getlength(t)<=maxw,(card,t)
  d.text((x,y),t,font=f,anchor=align,fill=shade)
 step=min(19,154//max(1,len(lines)))
 top=108-len(lines)*step//2
 line(title,top,17 if lines else 24,shade=145)
 d.line((30,top+15,201,top+15),fill=145,width=1)
 for j,s in enumerate(lines):
  y=top+32+step*j
  if '|' in s:
   a,b=s.split('|')
   line(a,y,12,'lm',9,120 if 'Hippo' in a else 93,145);line(b,y,13,'rm',223,87 if 'Hippo' in a else 117)
  elif s.startswith('#'):line(s[1:],y,12,shade=145)
  else:line(s,y)
 # Encode both ink colors with a common background.
 a=binary(img);gold=binary(img.point([255 if 85<=x<=160 else 0 for x in range(256)]))
 tones=b''.join(bytes([value if j&m else 8 for m in (8,4,2,1)])+chroma for value,chroma in [(240,bytes((0,0))),(187,bytes((210,24)))] for j in range(16))
 book+=tones
 a+=np.where(gold.any(1,keepdims=True),236,220).astype('u1')
 a=a.reshape(56,58,4)
 v=np.concatenate((ids,a),axis=1)
 blocks=[bytes([0]) if min(item)==max(item) and item[0] in (220,236) else item.tobytes() for item in v.reshape(-1,4)]
 return book,blocks
def encode(card,key):
 book,blocks=page_cache(card);parts=b''
 for i in range(2):
  header=struct.pack('>6H',0x1000 if key and i==0 else 0x1100,0,0,0,112,320)
  items=blocks[i*2240:(i+1)*2240]
  if key:
   extra=block(0x2000,book)+block(0x2200,bytes([8]*4+[0,0])) if not i else block(0x2100,b'')+block(0x2300,b'')
  else:
   extra=block(0x2100,b'')+block(0x2300,b'')
   items=[item if len(item)==4 else b'' for item in items]
  parts+=strip(header,extra+encode_vec(items,key))
 return frame(struct.pack('>IHHHH',0 if key else 0x1000000,320,224,2,0),parts)
page_cache=functools.lru_cache(None)(page)
encoded=functools.lru_cache(None)(encode)
def credits(name,write):
 b=bytearray((src/(name+'.CPK')).read_bytes())
 starts=spec['STAFF_frames'] if name=='STAFF' else list(range(17))
 n=0
 for j,(x,l,t,d) in enumerate(samples(b)):
  if t==0xffffffff:continue
  if n in starts:struct.pack_into('>I',b,64+j*16+8,t&0x7fffffff)
  n+=1
 def edit(data,time,i):
  idx=bisect.bisect_right(starts,i)-1
  return encoded(spec[name][idx],i in starts or data[0]==0)
 result=repack(b,edit)
 if write:(dest/(name+'.CPK')).write_bytes(result)
if __name__=='__main__':
 for name in ['STAFF','ED2PRJ_0']:credits(name,'--write' in sys.argv)
