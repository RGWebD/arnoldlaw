"""Curate Google photos -> WebP set. Source /workspace/lead7/img/gNN.jpg"""
from PIL import Image,ImageFilter
import os
SRC='/workspace/lead7/img';OUT='/workspace/lead7/site-src/img'
P=[ # id, name, crop(fractions) or None, maxw
 (1,'courtroom-jim-jimmy-arnold',None,2000),
 (23,'attorneys-clay-county-courthouse',None,1600),
 (30,'jimmy-and-jim-arnold-handshake',None,1400),
 (14,'attorneys-reviewing-at-lectern',None,1400),
 (27,'attorneys-law-library',None,1600),
 (31,'jim-arnold-office-sign',None,1600),
 (34,'jim-arnold-portrait',None,1300),
 (32,'jimmy-arnold-portrait',None,1300),
 (33,'jimmy-arnold-black-white',None,1300),
 (15,'fourth-judicial-circuit-doors',None,1300),
 (16,'conference-room-law-library',None,1600),
 (18,'arnold-law-waiting-room',None,1600),
 (11,'office-portico-entrance',None,1600),
 (13,'law-offices-lj-arnold-iii-door',None,1600),
 (29,'office-from-orange-ave',None,1600),
 (10,'clay-county-courthouse-clock-tower',None,1400),
 (19,'courthouse-flags',None,1300),
 (20,'historic-group-photo',(0.04,0.06,0.96,0.94),1600),
 (26,'jim-arnold-historic-photo',None,1600),
 (36,'florida-seal-glass',None,1300),
 (2,'jimmy-arnold-bobblehead',None,1171),
]
os.makedirs(OUT,exist_ok=True)
for i,name,crop,mw in P:
  im=Image.open(f'{SRC}/g{i:02d}.jpg').convert('RGB')
  if crop:
    w,h=im.size;im=im.crop((int(crop[0]*w),int(crop[1]*h),int(crop[2]*w),int(crop[3]*h)))
  if im.width>mw: im=im.resize((mw,round(im.height*mw/im.width)),Image.LANCZOS)
  im.save(f'{OUT}/{name}.webp','WEBP',quality=74,method=6)
  print(name,im.size,os.path.getsize(f'{OUT}/{name}.webp')//1024,'KB')
