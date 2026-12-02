# Miniatura 1280x720 no estilo C (faixa do quadro + caixa preta com a pergunta) para os longos.
# uso: python3 miniatura.py roteiro_yt.json saida.jpg
import json, sys, os
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
sys.path.insert(0,'/home/claude/rv')
KIT='/home/claude/kit_rapvoz/rapvoz_identidade/'
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
IMG_REELS='/home/claude/entrega3'; IMG_YT=os.environ.get('IMG_YT','/home/claude/entrega_yt_img/rapvoz_youtube')
NOMEQ={'raiz':'RAIZ','por_tras_da_faixa':'POR TRÁS DA FAIXA','voce_sabia':'VOCÊ SABIA?','quebrada_que_transforma':'QUEBRADA QUE TRANSFORMA','do_bronx_pro_mundo':'DO BRONX PRO MUNDO','mulheres_no_mic':'MULHERES NO MIC'}
r=json.load(open(sys.argv[1])); out=sys.argv[2]; m=r['mini']; Q=r['quadro']
W,H=1280,720
def hexrgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
COR=hexrgb(r['cor']); TXT=(0,0,0) if (0.299*COR[0]+0.587*COR[1]+0.114*COR[2])>140 else (255,255,255)
def cover(im,w,h):
    s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=(im.width-w)//2; y=(im.height-h)//2; return im.crop((x,y,x+w,y+h))
def path(n):
    v,s=n.split('/'); return os.path.join(IMG_YT if v.startswith('yt_') else ('/home/claude/entrega_codex/rv_raiz_001' if v=='rv_raiz_001' else IMG_REELS),v,'imagens',s+'.png')
capa=path(r['id']+'/y00_capa')
if os.path.exists(capa) and not m.get('sem_capa'):
    im=cover(Image.open(capa).convert('RGB'),W,H)
    im=ImageEnhance.Brightness(im).enhance(0.9)
else:
    im=cover(Image.open(KIT+Q+'/fundo_01.png').convert('RGB'),W,H)
    im=ImageEnhance.Brightness(ImageEnhance.Color(im).enhance(0.7)).enhance(0.5)
    s=Image.open(path(m['img'])).convert('RGBA'); bw,bh=600,560
    k=min(bw/s.width,bh/s.height); s=s.resize((int(s.width*k),int(s.height*k)),Image.LANCZOS)
    s=s.rotate(-3,expand=True,resample=Image.BICUBIC)
    im.paste(s,(int(960-s.width/2),int(380-s.height/2)),s)
d=ImageDraw.Draw(im)
# faixa do quadro
fq=ImageFont.truetype(AN,46); tq=NOMEQ[Q]; wq=d.textlength(tq,font=fq)
d.rectangle((0,48,wq+90,118),fill=COR); d.text((50,50),tq,font=fq,fill=TXT)
# caixa preta com a pergunta (lado esquerdo)
ls=m['linhas']; maxw=600
fs=[]
for l in ls:
    sz=110
    while d.textlength(l,font=ImageFont.truetype(AN,sz))>maxw and sz>50: sz-=4
    fs.append(ImageFont.truetype(AN,sz))
sz=min(f.size for f in fs); f=ImageFont.truetype(AN,sz); lh=int(sz*1.12)
bh=lh*len(ls)+50; y0=int(max(150,(H-bh)/2+40)); bw=int(max(d.textlength(l,font=f) for l in ls))+70
d.rectangle((40,y0,40+bw,y0+bh),fill=(10,10,10))
y=y0+20
for i,l in enumerate(ls):
    d.text((75,y),l,font=f,fill=COR if i==len(ls)-1 else (255,255,255)); y+=lh
im.save(out,quality=92); print(out,im.size)
