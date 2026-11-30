"""Clean versions of Arnold Law's real logo (arnold3.png from arnoldlawyers.com). No redraw: recolour only."""
from PIL import Image,ImageDraw,ImageFont
import numpy as np,os
B='/workspace/lead7/site-src/brand'
src=Image.open(f'{B}/_source-arnold3.png').convert('RGBA')
src=src.crop(src.getbbox())
a=np.array(src).astype(float)
hl=(a[...,3]<80)&(a[...,0]>235)&(a[...,1]>235)&(a[...,2]>235)
a[...,3]=np.where(hl,0,a[...,3])  # drop the 20% white 'glass' highlight inside the A (invisible on white, a grey patch on dark)
r,g,b,al=a[...,0],a[...,1],a[...,2],a[...,3]
sat=(np.max(a[...,:3],-1)-np.min(a[...,:3],-1))
gray=sat<40  # wordmark pixels (#303030); mark is blue
def variant(text_rgb=None,mark_rgb=None):
  o=a.copy()
  if text_rgb is not None:
    for k in range(3): o[...,k]=np.where(gray,text_rgb[k],o[...,k])
  if mark_rgb is not None:
    for k in range(3): o[...,k]=np.where(~gray,mark_rgb[k],o[...,k])
  return Image.fromarray(o.astype('uint8'),'RGBA')
def save(im,name,w=1200):
  im.save(f'{B}/{name}.png'); s=im.resize((w,round(im.height*w/im.width)),Image.LANCZOS); s.save(f'{B}/{name}-{w}.png'); s.save(f'{B}/{name}-{w}.webp','WEBP',quality=92)
save(variant(),'logo-original')
save(variant((247,241,222)),'logo-light')               # ivory wordmark for dark backgrounds
save(variant((255,255,255),(255,255,255)),'logo-white')
save(variant((15,28,46),(15,28,46)),'logo-navy')
# mark only (circle A/L monogram)
W=src.width; cols=np.where(al.max(0)>0)[0]
mx=622-31
src=Image.fromarray(a.astype('uint8'),'RGBA')
mark=src.crop((0,0,mx,src.height)); mark=mark.crop(mark.getbbox())
mk=Image.new('RGBA',(max(mark.size),)*2,(0,0,0,0)); mk.paste(mark,((mk.width-mark.width)//2,(mk.height-mark.height)//2),mark)
mk.save(f'{B}/mark.png'); mk.resize((512,512),Image.LANCZOS).save(f'{B}/mark-512.webp','WEBP',quality=92)
mw=np.array(mk).astype(float); 
for k in range(3): mw[...,k]=255
Image.fromarray(mw.astype('uint8')).save(f'{B}/mark-white.png')
# favicons: mark on ivory disc for contrast
def fav(s):
  big=Image.new('RGBA',(1024,1024),(0,0,0,0)); d=ImageDraw.Draw(big); d.ellipse((0,0,1023,1023),fill=(247,241,222,255))
  m=mk.resize((880,880),Image.LANCZOS); big.paste(m,(72,72),m); return big.resize((s,s),Image.LANCZOS)
for s in (16,32,48,180,192,512): fav(s).save(f'{B}/favicon-{s}.png')
fav(256).save(f'{B}/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
print('ok',src.size,mk.size)
