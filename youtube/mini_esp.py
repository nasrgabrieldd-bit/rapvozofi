# Miniaturas dos especiais: fundo do Codex (lote 5) + faixa do quadro + caixa preta com o título à esquerda
import sys
from PIL import Image, ImageDraw, ImageFont, ImageEnhance, ImageOps
AN='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
SRC='/home/claude/entrega_l5/rapvoz_lote5/miniaturas/imagens/'
Q={'linha_do_rap':('LINHA DO RAP',(255,199,44)),'mito_ou_fato':('MITO OU FATO?',(230,57,70)),'caderno_do_rap':('CADERNO DO RAP',(46,196,182)),'aula_do_rap':('AULA DO RAP',(201,162,39))}
E={'esp_01':('linha_do_rap','mini_esp_02',['A LINHA DO','RAP NACIONAL','1980 A 2026'],0),
   'esp_02':('mito_ou_fato','mini_esp_03',['AS FERRAMENTAS','DO RAP:','MITO OU FATO?'],0),
   'esp_03':('linha_do_rap','mini_esp_05',['A LINHA DO','TRAP BR','ATLANTA A LISBOA'],0),
   'esp_04':('caderno_do_rap','mini_esp_04',['O RAP DO','NORDESTE','ATÉ O GRAMMY'],0),
   'esp_05':('mito_ou_fato','mini_esp_07',['GRAFITE','NO BRASIL:','MITO OU FATO?'],0),
   'esp_06':('linha_do_rap','mini_esp_05',['A LINHA DO','RAP CARIOCA','1993 A 2026'],1),
   'esp_07':('caderno_do_rap','mini_esp_08',['O RAP','EM 2026','O QUE ROLOU'],0)}
def cover(im,w,h):
    s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=(im.width-w)//2; y=(im.height-h)//2; return im.crop((x,y,x+w,y+h))
for k,(q,src,ls,var) in E.items():
    im=cover(Image.open(SRC+src+'.png').convert('RGB'),1280,720)
    if var:  # variação para não repetir a mesma miniatura de outro especial
        h,s,v=im.convert('HSV').split(); h=h.point(lambda x:(x+40)%256); im=Image.merge('HSV',(h,s,v)).convert('RGB')
    d=ImageDraw.Draw(im); nome,cor=Q[q]
    fq=ImageFont.truetype(AN,46); wq=d.textlength(nome,font=fq)
    d.rectangle((0,48,wq+90,118),fill=cor); d.text((50,50),nome,font=fq,fill=(0,0,0))
    maxw=560; sz=110
    while max(d.textlength(l,font=ImageFont.truetype(AN,sz)) for l in ls)>maxw: sz-=4
    f=ImageFont.truetype(AN,sz); lh=int(sz*1.12); bh=lh*len(ls)+50; y0=int(max(150,(720-bh)/2+40)); bw=int(max(d.textlength(l,font=f) for l in ls))+70
    d.rectangle((40,y0,40+bw,y0+bh),fill=(10,10,10)); y=y0+20
    for i,l in enumerate(ls): d.text((75,y),l,font=f,fill=cor if i==len(ls)-1 else (255,255,255)); y+=lh
    im.save(f'/home/claude/rapvozofi/youtube/videos/{k}_mini.jpg',quality=92); print(k)
