# Miniatura v2 (teste): 1 objeto grande com contorno de adesivo, no máximo 4 palavras gigantes,
# palavra-chave em faixa da cor do quadro, etiqueta do quadro pequena. Nada no canto inferior direito (tempo do vídeo).
# uso: python3 thumb_v2.py saida.jpg QUADRO COR "LINHA 1" "LINHA 2" recorte.png [crop x0,y0,x1,y1] [selo]
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance, ImageChops
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
KIT='/home/claude/kit_rapvoz/rapvoz_identidade/'
NOMEQ={'raiz':'RAIZ','por_tras_da_faixa':'POR TRÁS DA FAIXA','voce_sabia':'VOCÊ SABIA?','quebrada_que_transforma':'QUEBRADA QUE TRANSFORMA','do_bronx_pro_mundo':'DO BRONX PRO MUNDO','mulheres_no_mic':'MULHERES NO MIC','rap_no_gta':'RAP & GTA'}
out,Q,cor,l1,l2,rec=sys.argv[1:7]
crop=tuple(int(v) for v in sys.argv[7].split(',')) if len(sys.argv)>7 and sys.argv[7] else None
selo=sys.argv[8] if len(sys.argv)>8 else ''
W,H=1280,720
C=tuple(int(cor.lstrip('#')[i:i+2],16) for i in (0,2,4))
dark=(0.299*C[0]+0.587*C[1]+0.114*C[2])>140
def cover(im,w,h):
    s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=(im.width-w)//2; y=(im.height-h)//2; return im.crop((x,y,x+w,y+h))
# fundo: textura do quadro bem escura + luz da cor do quadro atrás do objeto
bg=cover(Image.open(KIT+Q+'/fundo_01.png').convert('RGB'),W,H)
bg=ImageEnhance.Brightness(ImageEnhance.Color(bg).enhance(0.4)).enhance(0.28)
glow=Image.new('L',(W,H),0); g=ImageDraw.Draw(glow); g.ellipse((560,-120,1360,840),fill=170)
glow=glow.filter(ImageFilter.GaussianBlur(120))
bg=Image.composite(Image.new('RGB',(W,H),C),bg,glow)
# objeto
s=Image.open(rec).convert('RGBA')
if crop: s=s.crop(crop)
k=min(700/s.height,600/s.width); s=s.resize((int(s.width*k),int(s.height*k)),Image.LANCZOS)
a=s.getchannel('A').point(lambda v:255 if v>40 else 0)
pad=24; big=Image.new('L',(s.width+2*pad,s.height+2*pad),0); big.paste(a,(pad,pad))
contorno=big.filter(ImageFilter.MaxFilter(17))
sticker=Image.new('RGBA',big.size,(0,0,0,0)); sticker.paste((255,255,255,255),(0,0),contorno); sticker.paste(s,(pad,pad),s)
sticker=sticker.rotate(-4,expand=True,resample=Image.BICUBIC)
sh=Image.new('RGBA',sticker.size,(0,0,0,0)); sh.paste((0,0,0,170),(0,0),sticker.getchannel('A')); sh=sh.filter(ImageFilter.GaussianBlur(14))
cx=1000; x=int(cx-sticker.width/2); y=int(H/2-sticker.height/2)+10
bg.paste(sh,(x+14,y+18),sh); bg.paste(sticker,(x,y),sticker)
d=ImageDraw.Draw(bg)
# etiqueta pequena do quadro
fq=ImageFont.truetype(AN,30); tq=NOMEQ[Q]; wq=d.textlength(tq,font=fq)
d.rectangle((40,40,40+wq+32,88),fill=C); d.text((56,43),tq,font=fq,fill=(0,0,0) if dark else (255,255,255))
# texto: no máximo 2 linhas, gigante
maxw=600
def fit(t,start):
    sz=start
    while d.textlength(t,font=ImageFont.truetype(AN,sz))>maxw and sz>80: sz-=6
    return ImageFont.truetype(AN,sz)
f1=fit(l1,165); f2=fit(l2,165); sz=min(f1.size,f2.size); f1=f2=ImageFont.truetype(AN,sz)
bbx=d.textbbox((0,0),l2,font=f2)
bloco=int(sz*1.2)+bbx[3]+(100 if selo else 0)
y1=max(105,int((H-bloco)/2))
# linha 1 branca com sombra
for dx,dy in ((6,6),):
    d.text((60+dx,y1+dy),l1,font=f1,fill=(0,0,0))
d.text((60,y1),l1,font=f1,fill=(255,255,255))
# linha 2 dentro da faixa da cor do quadro
y2=y1+int(sz*1.2); w2=d.textlength(l2,font=f2)
bb=d.textbbox((0,0),l2,font=f2)
d.rectangle((44,y2+bb[1]-14,60+w2+18,y2+bb[3]+14),fill=C)
d.text((60,y2),l2,font=f2,fill=(0,0,0) if dark else (255,255,255))
if selo:
    fs=ImageFont.truetype(AN,40); ws=d.textlength(selo,font=fs)
    yy=y2+bb[3]+30
    d.rectangle((44,yy,44+ws+36,yy+64),fill=(255,255,255)); d.text((62,yy+4),selo,font=fs,fill=(10,10,10))
bg.save(out,quality=92); print(out)
