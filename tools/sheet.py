from PIL import Image,ImageDraw,ImageFont
G='/usr/share/fonts/truetype/sand-box/google'
B='/workspace/lead7/site-src/brand'
def F(p,s):
  f=ImageFont.truetype(p,s); return f
BOD=f'{G}/Bodoni Moda/BodoniModa-VariableFont_opsz,wght.ttf'; COU=f'{G}/Courier Prime/CourierPrime-Bold.ttf'; JO=f'{G}/Jost/Jost-VariableFont_wght.ttf'
W,H=2400,1700
im=Image.new('RGB',(W,H),'#f7f1de');d=ImageDraw.Draw(im)
d.text((80,60),'ARNOLD LAW · BRAND SHEET (DESIGN PREVIEW)',font=F(COU,30),fill='#7a3a24')
d.text((80,105),'Their real logo, cleaned and recoloured. Nothing redrawn.',font=F(BOD,62),fill='#0f1c2e')
def paste(name,box,bg,w):
  x,y,x2,y2=box; d.rounded_rectangle(box,24,fill=bg)
  l=Image.open(f'{B}/{name}.png'); l=l.resize((w,round(l.height*w/l.width)),Image.LANCZOS)
  im.paste(l,(x+(x2-x-l.width)//2,y+(y2-y-l.height)//2),l)
def lab(t,x,y): d.text((x,y),t,font=F(COU,24),fill='#3a3a3a')
paste('logo-original',(80,230,1180,640),'#ffffff',900); lab('1  ORIGINAL (from arnoldlawyers.com, background-free)',80,650)
paste('logo-light',(1220,230,2320,640),'#0f1c2e',900); lab('2  LIGHT: ivory wordmark for navy/mahogany',1220,650)
paste('logo-white',(80,710,780,1000),'#5b2a1c',560); lab('3  ONE-COLOUR WHITE',80,1010)
paste('logo-navy',(820,710,1520,1000),'#ecd9a6',560); lab('4  ONE-COLOUR NAVY',820,1010)
d.rounded_rectangle((1560,710,2320,1000),24,fill='#ffffff')
m=Image.open(f'{B}/mark.png').resize((220,220),Image.LANCZOS); im.paste(m,(1600,745),m)
x=1860
for s in (180,48,32,16):
  f=Image.open(f'{B}/favicon-{s}.png'); 
  sh=min(s,120); f2=f.resize((sh,sh),Image.NEAREST) if s<=48 else f.resize((sh,sh),Image.LANCZOS)
  im.paste(f,(x,860-s//2),f); x+=s+30
lab('5  MARK + FAVICONS (180/48/32/16, actual size)',1560,1010)
# palette
P=[('Courtroom navy','#0f1c2e'),('Logo blue','#0078c0'),('Sky blue','#3098d0'),('Mahogany','#5b2a1c'),('Brass','#c9a25a'),('Manila','#ecd9a6'),('Legal pad','#f7f1de'),('Red tape','#b3261e')]
for i,(n,h) in enumerate(P):
  x=80+i*285; d.rounded_rectangle((x,1090,x+255,1260),18,fill=h,outline='#00000022')
  d.text((x,1272),n,font=F(JO,28),fill='#0f1c2e'); d.text((x,1306),h.upper(),font=F(COU,24),fill='#555')
d.text((80,1390),'Bodoni Moda — display',font=F(BOD,64),fill='#0f1c2e')
d.text((80,1480),'COURIER PRIME — DOCKET LABELS, EXHIBIT TABS',font=F(COU,34),fill='#7a3a24')
d.text((80,1540),'Jost — body copy, clean and readable at any size.',font=F(JO,36),fill='#0f1c2e')
u=Image.open(f'{B}/_source-umbrella-logo.png').convert('RGB'); u=u.crop((0,int(u.height*.22),u.width,int(u.height*.78))); u=u.resize((470,round(u.height*470/u.width)))
im.paste(u,(1840,1360)); d.text((1760,1360+u.height+8),'Also on their Google listing: umbrella mark,',font=F(COU,20),fill='#555'); d.text((1760,1360+u.height+34),'"Weathering Legal Storms Since 1973" (slogan used)',font=F(COU,20),fill='#555')
im.save('/workspace/lead7/brand-sheet.png'); im.save(f'{B}/brand-sheet.png')
