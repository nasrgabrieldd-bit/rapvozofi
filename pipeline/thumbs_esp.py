# Exemplos de miniatura (1280x720) dos 4 quadros especiais, cada um no seu estilo.
import random, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops
W,H=1280,720
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
MO='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
def an(s): return ImageFont.truetype(AN,s)
def mo(s,w=800):
    f=ImageFont.truetype(MO,s)
    try: f.set_variation_by_axes([w])
    except Exception: pass
    return f
def tag_rapvoz(im,cor=(233,51,53),x=None,y=40):
    d=ImageDraw.Draw(im); f=an(34); w=int(d.textlength('RAPVOZ',font=f))+28
    x=W-40-w if x is None else x
    d.rectangle((x,y,x+w,y+50),fill=(11,13,14)); d.text((x+14,y+2),'RAPVOZ',font=f,fill=cor)
def faixa(im,txt,bg,fg,x=0,y=40):
    d=ImageDraw.Draw(im); f=an(40); w=int(d.textlength(txt,font=f))
    d.rectangle((x,y,x+w+80,y+60),fill=bg); d.text((x+40,y+4),txt,font=f,fill=fg)
def papel(cor=(242,236,222),seed=1,amp=10):
    random.seed(seed); im=Image.new('RGB',(W,H),cor)
    n=Image.effect_noise((W//4,H//4),40).resize((W,H),Image.BICUBIC).convert('L')
    n2=Image.effect_noise((W,H),18).convert('L')
    base=Image.merge('RGB',[n]*3); fine=Image.merge('RGB',[n2]*3)
    im=Image.blend(im,ImageChops.multiply(im,base),amp/100); im=Image.blend(im,ImageChops.multiply(im,fine),0.08)
    return im

# 1 · LINHA DO RAP (mapa de metrô)
def linha():
    im=Image.new('RGB',(W,H),(27,25,24)); sheet=papel((243,238,226),2,8)
    mask=Image.new('L',(W,H),0); ImageDraw.Draw(mask).polygon([(60,70),(W-40,40),(W-20,H-50),(40,H-30)],fill=255)
    im.paste(sheet,(0,0),mask.filter(ImageFilter.GaussianBlur(1)))
    d=ImageDraw.Draw(im,'RGBA'); G=48
    def P(x,y): return (520+x*G,120+y*G)
    lines=[((255,213,0),[(0,9),(3,9),(6,6),(10,6),(13,3),(15,3)]),
           ((233,51,53),[(1,1),(4,4),(6,6),(6,10)]),
           ((0,87,255),[(2,11),(6,11),(6,6),(9,3),(9,0)]),
           ((50,230,90),[(11,10),(11,8),(9,6),(6,6),(4,8)])]
    for col,pts in lines:
        xy=[P(*p) for p in pts]; d.line(xy,fill=col,width=16,joint='curve')
        for p in xy: d.ellipse((p[0]-9,p[1]-9,p[0]+9,p[1]+9),fill='white',outline=col,width=5)
    c=P(6,6); d.rounded_rectangle((c[0]-26,c[1]-26,c[0]+26,c[1]+26),radius=26,fill='white',outline=(20,20,20),width=6)
    # placa da estação
    d.rectangle((c[0]+40,c[1]+30,c[0]+300,c[1]+96),fill=(20,20,20)); d.text((c[0]+58,c[1]+33),'SÃO BENTO',font=an(46),fill='white')
    # título impresso
    f=an(92); d.text((70,190),'A LINHA',font=f,fill=(20,20,20)); d.text((70,290),'SÃO BENTO',font=f,fill=(20,20,20))
    d.rectangle((72,410,470,424),fill=(255,213,0))
    # contador mecânico
    d.rounded_rectangle((70,460,420,550),radius=10,fill=(30,30,30));
    for i,ch in enumerate('1984'): d.rectangle((86+i*44,474,124+i*44,536),fill=(245,245,240)); d.text((92+i*44,470),ch,font=an(52),fill=(20,20,20))
    d.text((276,478),'→ 94',font=an(52),fill=(255,213,0))
    faixa(im,'LINHA DO RAP',(255,213,0),(11,13,14),0,40); tag_rapvoz(im)
    vig=Image.new('L',(W,H),0); ImageDraw.Draw(vig).ellipse((-200,-150,W+200,H+150),fill=255)
    im=Image.composite(im,Image.blend(im,Image.new('RGB',(W,H),(0,0,0)),0.35),vig.filter(ImageFilter.GaussianBlur(120)))
    return im

# 2 · DESTINO RAP (pôster em serigrafia)
def destino():
    random.seed(5); im=papel((238,228,206),3,6); d=ImageDraw.Draw(im)
    bands=[(32,38,74),(64,52,110),(201,72,72),(244,142,58),(250,200,90)]
    y=0
    for i,c in enumerate(bands):
        h=[150,90,70,60,80][i]; d.rectangle((0,y,W,y+h),fill=c)
        nc=bands[i+1] if i+1<len(bands) else c
        for k in range(5): d.rectangle((0,y+h-24+k*6,W,y+h-24+k*6+max(1,5-k)),fill=nc)
        y+=h
    d.ellipse((860,250,1060,450),fill=(255,226,120))
    def predios(base,cor,seed,hmin,hmax,off=(0,0)):
        random.seed(seed); x=0
        while x<W:
            w=random.randint(50,120); h=random.randint(hmin,hmax)
            d.rectangle((x+off[0],base-h+off[1],x+w+off[0],H),fill=cor); x+=w+random.randint(0,6)
    predios(560,(150,60,80),7,120,260,(2,1)); predios(560,(120,48,70),7,120,260)
    predios(640,(40,32,60),9,80,190,(3,2)); predios(640,(28,24,46),9,80,190)
    d.rectangle((0,640,W,H),fill=(20,18,30))
    # bilhete
    tk=Image.new('RGB',(560,250),(18,18,22)); td=ImageDraw.Draw(tk)
    td.text((30,20),'BRONX',font=an(84),fill=(250,200,90)); td.text((30,118),'→ COMPTON',font=an(70),fill=(240,235,225))
    for k in range(0,250,16): td.ellipse((548,k,568,k+10),fill=(238,228,206))
    im.paste(tk.rotate(3,expand=True,fillcolor=(0,0,0)),(60,300),tk.convert('L').point(lambda v:255).rotate(3,expand=True))
    d=ImageDraw.Draw(im); d.rectangle((70,560,420,624),fill=(244,142,58)); d.text((86,562),'4.500 KM DE RAP',font=an(48),fill=(18,18,22))
    faixa(im,'DESTINO RAP',(244,142,58),(18,18,22),0,40); tag_rapvoz(im)
    return im

# 3 · MITO OU FATO? (dossiê em retícula)
def mito():
    im=papel((240,230,208),4,10); d=ImageDraw.Draw(im,'RGBA')
    for layer,(col,ang,cx,cy) in enumerate([((233,51,53,150),15,1300,-40),((30,30,30,110),45,1280,760)]):
        step=24; a=math.radians(ang)
        for i in range(-40,80):
            for j in range(-40,80):
                x=i*step*math.cos(a)-j*step*math.sin(a); y=i*step*math.sin(a)+j*step*math.cos(a)
                if not(0<=x<W and 0<=y<H): continue
                r=max(0,1-math.hypot(x-cx,y-cy)/460)*step*0.72
                if r>1: d.ellipse((x-r,y-r,x+r,y+r),fill=col)
    # pasta do caso
    d.rectangle((60,150,700,600),fill=(250,244,230),outline=(20,20,20),width=6)
    d.rectangle((60,120,260,156),fill=(250,244,230),outline=(20,20,20),width=6)
    d.text((84,166),'CASO Nº 001 · PROVA 3',font=mo(26),fill=(20,20,20))
    f=an(86); y=210
    for l in ['O HIP-HOP','NASCEU NUMA','FESTA SÓ?']: d.text((90,y),l,font=f,fill=(20,20,20)); y+=110
    # carimbo
    st=Image.new('RGBA',(520,230),(0,0,0,0)); sd=ImageDraw.Draw(st)
    sd.rounded_rectangle((10,10,510,220),radius=26,outline=(205,28,38,255),width=18)
    sd.rounded_rectangle((34,34,486,196),radius=16,outline=(205,28,38,255),width=7)
    sd.text((70,24),'MITO?',font=an(160),fill=(205,28,38,255))
    noise=Image.effect_noise(st.size,90).convert('L').point(lambda v:0 if v<35 else 255)
    st.putalpha(ImageChops.multiply(st.getchannel('A'),noise))
    st=st.rotate(-12,expand=True)
    im.paste(st,(690,250),st)
    faixa(im,'MITO OU FATO?',(20,20,20),(240,230,208),0,40); tag_rapvoz(im)
    return im

# 4 · RAP NO BEAT (game show)
def beat():
    im=Image.new('RGB',(W,H),(124,58,237)); d=ImageDraw.Draw(im)
    for k in range(-H,W+H,70): d.polygon([(k,0),(k+35,0),(k+35-H,H),(k-H,H)],fill=(144,86,246))
    d.rectangle((0,560,W,H),fill=(80,30,170)); d.line((0,560,W,560),fill=(20,16,30),width=8)
    def shadowed(xy,fill,r=24,off=12):
        x0,y0,x1,y1=xy; d.rounded_rectangle((x0+off,y0+off,x1+off,y1+off),radius=r,fill=(20,16,30))
        d.rounded_rectangle(xy,radius=r,fill=fill,outline=(20,16,30),width=8)
    def bean(cx,base,col,patch,mouth=True,arm_up=False):
        d.ellipse((cx-70+10,base-200+10,cx+70+10,base+10),fill=(20,16,30))
        d.ellipse((cx-70,base-200,cx+70,base),fill=col,outline=(20,16,30),width=8)
        d.ellipse((cx-38,base-90,cx+38,base-20),fill=patch,outline=(20,16,30),width=6)
        for ex in (-24,24):
            d.ellipse((cx+ex-13,base-160,cx+ex+13,base-124),fill=(20,16,30)); d.ellipse((cx+ex-6,base-155,cx+ex+1,base-147),fill='white')
        d.ellipse((cx-16,base-118,cx+16,base-96),fill=(20,16,30))
        if arm_up:
            d.line((cx+60,base-120,cx+110,base-200),fill=(20,16,30),width=22); d.line((cx+60,base-120,cx+110,base-200),fill=col,width=10)
    bean(900,600,(255,213,0),(255,240,170),arm_up=True); bean(1110,600,(50,230,90),(190,250,200))
    # estrela de acerto
    cx,cy=1000,250; pts=[]
    for i in range(16):
        r=120 if i%2==0 else 70; a=i*math.pi/8; pts.append((cx+r*math.cos(a),cy+r*math.sin(a)))
    d.polygon([(x+10,y+10) for x,y in pts],fill=(20,16,30)); d.polygon(pts,fill=(255,46,136),outline=(20,16,30))
    d.text((cx-82,cy-46),'1973!',font=an(70),fill='white')
    shadowed((50,150,640,470),(255,255,255))
    f=an(84); d.text((84,170),'QUAL VEIO',font=f,fill=(20,16,30)); d.text((84,272),'PRIMEIRO?',font=f,fill=(124,58,237))
    d.text((88,382),'RODADA 1 · 5 PERGUNTAS',font=mo(30),fill=(20,16,30))
    shadowed((50,500,640,600),(255,213,0),r=18,off=10); d.text((80,502),'PLACAR  3 × 2',font=an(62),fill=(20,16,30))
    faixa(im,'RAP NO BEAT',(255,213,0),(20,16,30),0,40); tag_rapvoz(im)
    return im

for n,fn in [('esp_linha_do_rap',linha),('esp_destino_rap',destino),('esp_mito_ou_fato',mito),('esp_rap_no_beat',beat)]:
    fn().save(f'/home/claude/thumbs/{n}.jpg',quality=90); print(n)
