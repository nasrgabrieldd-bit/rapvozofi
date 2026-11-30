from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import os
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
MO='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
K='/home/claude/kit_rapvoz/rapvoz_identidade/raiz/'; I='/home/claude/entrega3/rv_raiz_007/imagens/'
AM=(255,213,0); W,H=1080,1920
def base(dark=0.45):
    b=Image.open(K+'fundo_01.png').convert('RGB').resize((W,H))
    return ImageEnhance.Brightness(b).enhance(dark)
def paste_fit(im,src,box):
    s=Image.open(src).convert('RGBA'); x0,y0,x1,y1=box
    r=min((x1-x0)/s.width,(y1-y0)/s.height); s=s.resize((int(s.width*r),int(s.height*r)))
    im.paste(s,(x0+(x1-x0-s.width)//2,y0+(y1-y0-s.height)//2),s)
def font(p,sz):
    f=ImageFont.truetype(p,sz)
    try: f.set_variation_by_axes([800])
    except Exception: pass
    return f
def ctext(d,y,txt,f,fill,stroke=0,sc=(0,0,0)):
    w=d.textlength(txt,font=f); d.text(((W-w)/2,y),txt,font=f,fill=fill,stroke_width=stroke,stroke_fill=sc)
def fit(d,txt,p,maxw,start):
    sz=start
    while d.textlength(txt,font=font(p,sz))>maxw: sz-=4
    return font(p,sz)
def tag(d,y,txt,bg,fg=(0,0,0),sz=64):
    f=font(AN,sz); w=d.textlength(txt,font=f); x=(W-w)/2
    d.rectangle((x-30,y-6,x+w+30,y+sz*1.25),fill=bg); d.text((x,y),txt,font=f,fill=fg)
def zona(im):  # guia da área segura do perfil (só para o mockup)
    d=ImageDraw.Draw(im,'RGBA'); d.rectangle((0,0,W,250),fill=(255,0,0,40)); d.rectangle((0,1500,W,H),fill=(255,0,0,40))
# A — Selo do quadro + manchete central
im=base(0.5); paste_fit(im,I+'c01_cena.png',(180,1040,900,1500)); d=ImageDraw.Draw(im)
tag(d,330,'RAIZ',AM,sz=110)
for i,l in enumerate(['UM DISCO','INDEPENDENTE','QUE VENDEU 1,5 MI']):
    f=fit(d,l,AN,900,140); ctext(d,500+i*165,l,f,(255,255,255),6)
d.rectangle((260,1000,820,1012),fill=AM)
im.save('A_selo_manchete.png')
# B — Palavra-tema gigante
im=base(0.4); paste_fit(im,I+'c04_disco.png',(240,1000,840,1480)); d=ImageDraw.Draw(im)
tag(d,300,'RAIZ  ·  RAP NACIONAL',AM,sz=56)
f=fit(d,'RACIONAIS',AN,980,300); ctext(d,430,'RACIONAIS',f,AM,8)
f2=font(MO,58)
for i,l in enumerate(['o disco independente','que vendeu 1,5 milhão']):
    ctext(d,790+i*76,l,f2,(255,255,255),3)
im.save('B_palavra_tema.png')
# C — Faixa de jornal com pergunta
im=base(0.55); paste_fit(im,I+'c02_cd.png',(200,980,880,1480)); d=ImageDraw.Draw(im)
d.rectangle((0,300,W,420),fill=AM); ctext(d,292,'RAIZ',font(AN,96),(0,0,0))
d.rectangle((60,470,W-60,900),fill=(10,10,10))
for i,l in enumerate(['COMO UM DISCO','SEM GRAVADORA','VENDEU 1,5 MILHÃO?']):
    f=fit(d,l,AN,880,130); ctext(d,495+i*130,l,f,(255,255,255) if i<2 else AM)
im.save('C_faixa_pergunta.png')
# prancha comparativa
ims=[Image.open(x) for x in ['A_selo_manchete.png','B_palavra_tema.png','C_faixa_pergunta.png']]
P=Image.new('RGB',(3*540+40,960+80),'white'); dd=ImageDraw.Draw(P)
for k,(im,t) in enumerate(zip(ims,['A · Selo + manchete','B · Palavra-tema gigante','C · Faixa + pergunta'])):
    P.paste(im.resize((540,960)),(10+k*550,70)); dd.text((20+k*550,20),t,font=font(MO,34),fill=(0,0,0))
P.save('capas_lote3_modelos.png')
