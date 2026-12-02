import math, random
from PIL import Image, ImageDraw, ImageFont, ImageChops
W,H=1280,720
K='/home/claude/fonts_ext/fontsource-kalam-5.3.0/files/kalam-latin-700-normal.woff'
P='/home/claude/fonts_ext/fontsource-patrick-hand-5.3.0/files/patrick-hand-latin-400-normal.woff'
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
INK=(30,30,34); YEL=(255,205,40); GRY=(80,80,92)
random.seed(3)
im=Image.new('RGB',(W,H),(251,250,246)); d=ImageDraw.Draw(im)
for x in range(13,W,26):
    for y in range(13,H,26): d.ellipse((x-1,y-1,x+1,y+1),fill=(214,208,198))
ov=Image.new('RGB',(W,H),(255,255,255)); od=ImageDraw.Draw(ov)
def marker(poly,col,ang=-20):
    od.polygon(poly,fill=col)
def wob(pts,w=4,closed=False):
    if closed: pts=pts+[pts[0],pts[1]]
    out=[]
    for i in range(len(pts)-1):
        (x0,y0),(x1,y1)=pts[i],pts[i+1]; n=max(2,int(math.hypot(x1-x0,y1-y0)/6))
        for k in range(n):
            t=k/n; out.append((x0+(x1-x0)*t+random.uniform(-1.2,1.2),y0+(y1-y0)*t+random.uniform(-1.2,1.2)))
    d.line(out,fill=INK,width=w,joint='curve')
def box(x,y,w,h):
    marker([(x+10,y+10),(x+w+10,y+10),(x+w+10,y+h+10),(x+10,y+h+10)],(205,205,212))
    return [(x,y),(x+w,y),(x+w,y+h),(x,y+h)]
# caixas do fluxo
fk=ImageFont.truetype(K,40); fp=ImageFont.truetype(P,30)
items=[('IDEIA',(700,170)),('LETRA',(990,170)),('BEAT',(990,420)),('VOZ',(700,420))]
polys=[]
for t,(x,y) in items: polys.append((t,box(x,y,210,150),(x,y)))
# setas gordas amarelas
for (x0,y0,x1,y1) in [(915,245,985,245),(1095,325,1095,415),(985,495,915,495)]:
    if y0==y1:
        s=1 if x1>x0 else -1
        marker([(x0,y0-14),(x1-s*22,y0-14),(x1-s*22,y0-28),(x1,y0),(x1-s*22,y0+28),(x1-s*22,y0+14),(x0,y0+14)],YEL)
    else:
        marker([(x0-14,y0),(x0+14,y0),(x0+14,y1-22),(x0+28,y1-22),(x0,y1),(x0-28,y1-22),(x0-14,y1-22)],YEL)
im=ImageChops.multiply(im,ov); d=ImageDraw.Draw(im)
for t,poly,(x,y) in polys:
    d.polygon(poly,fill=(251,250,246)); wob(poly,4,True)
    tw=d.textlength(t,font=fk); d.text((x+105-tw/2,y+45),t,font=fk,fill=INK)
d.text((712,600),'4 passos · do caderno ao palco',font=fp,fill=(91,88,82))
# microfone desenhado
cx,cy=800,350
# título em faixa amarela
ov=Image.new('RGB',(W,H),(255,255,255)); od=ImageDraw.Draw(ov)
od.polygon([(50,170),(640,160),(650,300),(60,310)],fill=YEL); od.polygon([(60,330),(560,322),(566,440),(66,448)],fill=YEL)
im=ImageChops.multiply(im,ov); d=ImageDraw.Draw(im)
ft=ImageFont.truetype(K,92)
d.text((80,170),'COMO NASCE',font=ft,fill=INK); d.text((90,330),'UM RAP?',font=ft,fill=INK)
d.text((84,480),'o caminho de uma música,',font=ImageFont.truetype(P,40),fill=(91,88,82))
d.text((84,528),'desenhado passo a passo',font=ImageFont.truetype(P,40),fill=(91,88,82))
wob([(80,590),(520,584)],5)
# identidade
f=ImageFont.truetype(AN,40); w=int(d.textlength('CADERNO DO RAP',font=f))
d.rectangle((0,40,w+80,100),fill=YEL); d.text((40,44),'CADERNO DO RAP',font=f,fill=INK)
f=ImageFont.truetype(AN,34); w=int(d.textlength('RAPVOZ',font=f))+28
d.rectangle((W-40-w,40,W-40,90),fill=(11,13,14)); d.text((W-40-w+14,42),'RAPVOZ',font=f,fill=(233,51,53))
im.save('/home/claude/thumbs/esp_caderno_do_rap.jpg',quality=90)
