# Dusk Labs profile image, drawn in code. Run: python3 make_profile.py
from PIL import Image, ImageDraw, ImageFilter
import math, random
S=2400; random.seed(7)
img=Image.new("RGB",(S,S))
px=img.load()
top=(42,32,92); mid=(122,66,120); bot=(240,150,70)
for y in range(S):
    t=y/S
    c=tuple(int((top[i]*(1-t*1.6)+mid[i]*(t*1.6)) if t<.625 else (mid[i]*(1-(t-.625)/.375)+bot[i]*((t-.625)/.375))) for i in range(3))
    for x in range(S): px[x,y]=c
d=ImageDraw.Draw(img)
for _ in range(60):
    x,y=random.randint(100,S-100),random.randint(80,1100);r=random.choice([6,8,10,14])
    d.ellipse([x-r,y-r,x+r,y+r],fill=(255,240,210))
# hills
d.polygon([(0,1750)]+[(x,1650-int(90*math.sin(x/260))-int(30*math.sin(x/90))) for x in range(0,S+1,40)]+[(S,S),(0,S)],fill=(30,22,58))
d.rectangle([0,1900,S,S],fill=(22,16,44))
# glow layer
glow=Image.new("RGB",(S,S),(0,0,0));g=ImageDraw.Draw(glow)
lx,ly=1580,820
for r,a in ((620,70),(420,110),(260,170),(150,255)):
    g.ellipse([lx-r,ly-r,lx+r,ly+r],fill=(a,int(a*.62),int(a*.18)))
glow=glow.filter(ImageFilter.GaussianBlur(70))
from PIL import ImageChops
img=ImageChops.add(img,glow)
d=ImageDraw.Draw(img)
# lantern post
d.rectangle([lx-22,ly+110,lx+22,1950],fill=(18,12,34))
d.rectangle([lx-110,ly-130,lx+110,ly-100],fill=(18,12,34))
d.polygon([(lx-90,ly-100),(lx+90,ly-100),(lx+70,ly+120),(lx-70,ly+120)],fill=(255,206,110))
d.rectangle([lx-90,ly-100,lx+90,ly-84],fill=(18,12,34));d.rectangle([lx-70,ly+104,lx+70,ly+124],fill=(18,12,34))
d.line([lx,ly-100,lx,ly+120],fill=(220,150,50),width=10)
# slime
cx,cy=1000,1580
d.ellipse([cx-470,cy+250,cx+470,cy+340],fill=(14,10,28))
sl=Image.new("RGBA",(S,S),(0,0,0,0));s=ImageDraw.Draw(sl)
s.ellipse([cx-440,cy-330,cx+440,cy+310],fill=(120,226,164,255))
s.ellipse([cx-440,cy-60,cx+440,cy+310],fill=(104,208,148,255))
s.ellipse([cx-260,cy-250,cx-80,cy-150],fill=(255,255,255,120))
img.paste(sl,(0,0),sl); d=ImageDraw.Draw(img)
for ex in (cx-130,cx+130):
    d.ellipse([ex-62,cy-60,ex+62,cy+90],fill=(18,48,34));d.ellipse([ex-24,cy-38,ex+8,cy-6],fill=(255,255,255))
d.arc([cx-70,cy+40,cx+70,cy+150],20,160,fill=(18,48,34),width=14)
# flask (lab) held beside slime, with a glow
fx,fy=1330,1640
d.polygon([(fx-26,fy-210),(fx+26,fy-210),(fx+26,fy-110),(fx+120,fy+90),(fx-120,fy+90),(fx-26,fy-110)],fill=(235,225,255))
d.polygon([(fx-70,fy-10),(fx+70,fy-10),(fx+112,fy+84),(fx-112,fy+84)],fill=(255,190,90))
d.rectangle([fx-34,fy-230,fx+34,fy-205],fill=(160,120,90))
out=img.resize((800,800),Image.LANCZOS)
out.save("profile.png")
# round-crop preview
m=Image.new("L",(800,800),0);ImageDraw.Draw(m).ellipse([0,0,799,799],fill=255)
pv=Image.new("RGB",(800,800),(255,255,255));pv.paste(out,(0,0),m);pv.save("profile_round_preview.png")
