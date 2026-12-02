import json, sys, math, subprocess, os
sys.path.insert(0,'/home/claude/rv/leg'); from legendas import blocos, quebra_linhas
from PIL import Image, ImageDraw, ImageFont, ImageFilter
KIT='/home/claude/kit_rapvoz/rapvoz_identidade/'
F_ANTON='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
F_MONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
F_BEBAS=os.path.expanduser('~/.fonts/BebasNeue-Regular.ttf')
F_MARK=os.path.expanduser('~/.fonts/PermanentMarker-Regular.ttf')
W,H=1080,1920; FPS=30
X0,X1,Y0,Y1=92,930,260,1400
rot=json.load(open(sys.argv[1])); tempos=json.load(open(sys.argv[2])); imgdir=sys.argv[3]; out=sys.argv[4]
only=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 and sys.argv[5] else None
Q=rot['quadro']; COR=rot['cor']
def hexrgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
CORRGB=hexrgb(COR)
TXTCOR=(11,13,14,255) if (0.299*CORRGB[0]+0.587*CORRGB[1]+0.114*CORRGB[2])>140 else (255,255,255,255)
def mont(sz,wght=800):
    f=ImageFont.truetype(F_MONT,sz)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f
cache={}
def load(name):
    if name in cache: return cache[name]
    if name.startswith('KIT:'):
        q,n=name[4:].split('/'); p=KIT+q+'/elementos/'+n+'.png'
    elif name.startswith('RAIZ001/'):
        p='/home/claude/entrega_codex/rv_raiz_001/rv_raiz_001/imagens/'+name.split('/')[1]+'.png'
    else:
        v,n=name.split('/'); p=os.path.join(imgdir,v,'imagens',n+'.png')
    im=Image.open(p).convert('RGBA'); cache[name]=im; return im
def is_cena(name):
    if name.startswith('KIT:'): return False
    im=load(name); return im.size==(1000,1250)
def fit_w(im,w):
    return im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
FBX='/home/claude/entrega2/rv_bronx_001/imagens/bx_fundo_corrigido.png'
fundo=Image.open(FBX if Q=='do_bronx_pro_mundo' else KIT+Q+'/fundo_01.png').convert('RGBA').resize((W,H))
FOPA=float(os.environ.get('FUNDO_OPAC','0.5'))
from PIL import ImageEnhance
fundo=ImageEnhance.Color(fundo).enhance(float(os.environ.get('FUNDO_SAT','0.6')))
_esc=Image.new('RGBA',(W,H),(8,8,10,int(255*(1-FOPA))))
fundo.alpha_composite(_esc)
grao=Image.open(KIT+'_comum/grao_overlay.png').convert('RGBA')
textura=Image.open(KIT+Q+'/textura_overlay.png').convert('RGBA')
etq=Image.open(KIT+Q+'/etiqueta.png').convert('RGBA'); etq=etq.resize((260,45),Image.LANCZOS)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
# ---------- static pieces
def _bal(words,f,maxw):
    # quebra equilibrada (sem viúva): menor nº de linhas, depois menor largura máxima
    n=len(words)
    for nl in (1,2,3):
        best=None
        import itertools
        for cuts in itertools.combinations(range(1,n),nl-1):
            idx=(0,)+cuts+(n,); ls=[' '.join(words[idx[i]:idx[i+1]]) for i in range(nl)]
            wmax=max(f.getlength(l) for l in ls)
            if wmax>maxw: continue
            pen=sum(30 for l in ls if l.startswith('·'))+sum(25 for l in ls[1:] if len(l)<=4)
            if '·' in words: pen+=sum(200 for c in cuts if words[c-1]!='·' and words[c]!='·')
            sc=wmax+pen
            if best is None or sc<best[0]: best=(sc,ls)
        if best: return best[1]
    return None
def caixa_titulo(txt):
    if not txt: return None
    maxw=X1-X0-40; words=txt.split(); sz=72
    while True:
        f=ImageFont.truetype(F_ANTON,sz); lines=_bal(words,f,maxw)
        if lines or sz<=40: break
        sz-=6
    if not lines: lines=[txt]
    lh=int(f.size*1.08); bw=int(max(f.getlength(l) for l in lines))+40; bh=lh*len(lines)+26
    im=Image.new('RGBA',(bw+10,bh+10),(0,0,0,0)); d=ImageDraw.Draw(im)
    # torn-ish yellow box
    import random; random.seed(len(txt))
    pts=[]
    for x in range(0,bw+1,18): pts.append((x,random.randint(0,6)))
    for y in range(0,bh+1,18): pts.append((bw-random.randint(0,6),y))
    for x in range(bw,-1,-18): pts.append((x,bh-random.randint(0,6)))
    for y in range(bh,-1,-18): pts.append((random.randint(0,6),y))
    d.polygon([(p[0]+5,p[1]+5) for p in pts],fill=(10,10,10,200))
    d.polygon(pts,fill=CORRGB+(255,))
    y=10
    for l in lines:
        d.text((20,y),l,font=f,fill=TXTCOR); y+=lh
    return im
LEG_MAXW=730; LEG_CX=540   # legenda centralizada na tela (x=540), caixa até 780 px
def legenda_img(txt):
    f=mont(50,800)
    lines=quebra_linhas(txt.split(),f.getlength,LEG_MAXW)[0] or [txt]
    lh=62; bw=int(max(f.getlength(l) for l in lines))+50; bh=lh*len(lines)+28
    im=Image.new('RGBA',(bw,bh),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,bw-1,bh-1),radius=14,fill=(244,235,221,245))
    y=12
    for l in lines:
        d.text(((bw-f.getlength(l))/2,y),l,font=f,fill=(11,13,14,255)); y+=lh
    return im
def marca_rapvoz():
    f=ImageFont.truetype(F_ANTON,40); txt='RAPVOZ'
    w=int(f.getlength(txt))+28; im=Image.new('RGBA',(w,58),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,w-1,57),fill=(11,13,14,235)); d.text((14,4),txt,font=f,fill=(CORRGB if TXTCOR[0]<128 else (244,235,221))+(255,))
    return im
MARCA=marca_rapvoz()
NOMEQ={'raiz':'RAIZ','por_tras_da_faixa':'POR TRÁS DA FAIXA','voce_sabia':'VOCÊ SABIA?','quebrada_que_transforma':'QUEBRADA QUE TRANSFORMA','do_bronx_pro_mundo':'DO BRONX PRO MUNDO','mulheres_no_mic':'MULHERES NO MIC'}
def etiqueta_quadro():
    f=ImageFont.truetype(F_BEBAS,50); txt=NOMEQ.get(Q,Q.upper()); w=int(f.getlength(txt))+36
    im=Image.new('RGBA',(w,58),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.polygon([(0,3),(w,0),(w-6,58),(4,55)],fill=(244,235,221,250)); d.text((18,3),txt,font=f,fill=(11,13,14,255))
    return im
ETQ=etiqueta_quadro()
def chunks(frase):
    parts=blocos(frase['texto'],mont(50,800).getlength,LEG_MAXW)
    tot=sum(len(p) for p in parts); t=frase['ini']; res=[]
    for p in parts:
        d=(frase['fim']-frase['ini'])*len(p)/tot; res.append((t,t+d,p)); t+=d
    return res
CH=[]
for c in tempos['cenas']:
    for fr in c['frases']: CH+=chunks(fr)
LEG={}
def tempo_palavra(ci,palavra):
    for fr in tempos['cenas'][ci]['frases']:
        i=fr['texto'].lower().find(palavra.lower())
        if i>=0: return fr['ini']+(fr['fim']-fr['ini'])*i/len(fr['texto'])
    return tempos['cenas'][ci]['ini']
TIT=[caixa_titulo(c.get('titulo','')) for c in rot['cenas']]
MK={}
DQ={'raiz':['seta_01','estrela','sublinhado','seta_02','rabisco_giz_1'],'por_tras_da_faixa':['seta_01','estrela','sublinhado','seta_02','x'],'voce_sabia':['interrogacao','raio','exclamacao','estrela','seta_01','olho'],'quebrada_que_transforma':['seta_01','estrela','sublinhado','seta_02','rabisco_pincel_preto'],'do_bronx_pro_mundo':['coroa_vermelha_1','seta_01','rabisco_vermelho_1','estrela','coroa_vermelha_2'],'mulheres_no_mic':['estrela_giz','microfone_giz','seta_01','riscos_giz_rosa','estrela']}
DECOR=['KIT:'+Q+'/'+x for x in DQ[Q]]
SCN={}
jornal=fit_w(Image.open(KIT+Q+'/elementos/jornal_vazio.png').convert('RGBA'),860) if os.path.exists(KIT+Q+'/elementos/jornal_vazio.png') else None
DUR_FONTES=float(rot.get('cauda',1.0))
# ---------- abertura: frase-gancho grande nos primeiros segundos
GANCHO=(rot.get('gancho') or rot['cenas'][0].get('titulo') or '').strip()
_f0=tempos['cenas'][0]['frases'][0]['fim']
T_HOOK=float(os.environ.get('T_HOOK', min(3.6,max(1.8,_f0)))) if GANCHO else 0
def hook_img(txt):
    txt=txt.upper(); words=txt.split(); maxw=860
    lines=None
    for sz in range(136,84,-4):
        f=ImageFont.truetype(F_ANTON,sz)
        lines,c=quebra_linhas(words,f.getlength,maxw)
        if lines and len(lines)<=2: break
        lines=None
    if not lines:
        for sz in range(116,70,-4):
            f=ImageFont.truetype(F_ANTON,sz); lines=_bal(words,f,maxw)
            if lines and len(lines)<=3: break
            lines=None
    if not lines: f=ImageFont.truetype(F_ANTON,72); lines=_bal(words,f,maxw) or [txt]
    lh=int(f.size*1.06); th=lh*len(lines)
    im=Image.new('RGBA',(W,th+60),(0,0,0,0)); d=ImageDraw.Draw(im); y=0
    for l in lines:
        w_=f.getlength(l); x=(W-w_)/2
        d.text((x+5,y+6),l,font=f,fill=(0,0,0,200)); d.text((x,y),l,font=f,fill=(255,255,255,255)); y+=lh
    wmax=max(f.getlength(l) for l in lines)
    d.rectangle(((W-wmax)/2,th+18,(W+wmax)/2,th+32),fill=CORRGB+(255,))
    return im
HOOK=hook_img(GANCHO) if GANCHO else None
def banda():
    b=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(b)
    for y in range(200,820):
        a=int(215*min(1,(y-200)/80)*min(1,(820-y)/140)); d.line((0,y,W,y),fill=(6,6,8,a))
    return b
BANDA=banda() if GANCHO else None
TOTAL=tempos['duracao']+DUR_FONTES
def sticker(im):
    m=max(im.width,im.height)+60; b=Image.new('RGBA',(m,m),(0,0,0,0)); d=ImageDraw.Draw(b)
    d.ellipse((0,0,m-1,m-1),fill=CORRGB+(255,)); b.alpha_composite(im,((m-im.width)//2,(m-im.height)//2)); return b
def paste_center(base,im,cx,cy,alpha=1.0):
    if alpha<1:
        a=im.getchannel('A').point(lambda v:int(v*alpha)); im=im.copy(); im.putalpha(a)
    base.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
def revelar(im,frac):
    if frac>=1: return im
    w=max(1,int(im.width*frac)); out_=Image.new('RGBA',im.size,(0,0,0,0)); out_.paste(im.crop((0,0,w,im.height)),(0,0)); return out_
def tela_fontes():
    im=fundo.copy(); d=ImageDraw.Draw(im)
    d.rectangle((X0,420,X1,1360),fill=(11,13,14,235))
    f=ImageFont.truetype(F_ANTON,80); d.text((X0+40,450),'FONTES',font=f,fill=CORRGB+(255,))
    fm=mont(36,700); y=580
    for s in rot['fontes']:
        words=s.split(); cur=''; lines=[]
        for w_ in words:
            tst=(cur+' '+w_).strip()
            if fm.getlength(tst)<=X1-X0-80: cur=tst
            else: lines.append(cur); cur=w_
        lines.append(cur)
        for i,l in enumerate(lines):
            d.text((X0+40,y),('• ' if i==0 else '  ')+l,font=fm,fill=(244,235,221,255)); y+=48
        y+=16
    im.alpha_composite(MARCA,(X1-MARCA.width,Y0)); im.alpha_composite(ETQ,(X0,Y0+6))
    return im
FONTES_IMG=None
def frame(t):
    global FONTES_IMG
    if False:
        pass
    else:
        ci=max(i for i,c in enumerate(tempos['cenas']) if c['ini']<=t or i==0)
        c=rot['cenas'][ci]; tc=tempos['cenas'][ci]; dt=t-tc['ini']; D=tc['fim']-tc['ini']
        first=(ci==0)
        im=fundo.copy()
        imgs=c['imgs']; cen=[i for i in imgs if is_cena(i)]; rec=[i for i in imgs if not is_cena(i)]
        if cen:
            sname=cen[0]
            if sname not in SCN: SCN[sname]=fit_w(load(sname),780)
            sc0=SCN[sname]; z=1.0+0.06*(dt/D)
            sc=sc0.resize((int(sc0.width*z),int(sc0.height*z)),Image.BILINEAR)
            e=1 if first else ease(dt/0.35)
            paste_center(im,sc,511,890+(1-e)*80,alpha=e)
            boxes={1:[(700,1120,430,430)],2:[(300,1130,380,380),(722,1130,380,380)],3:[(260,1130,320,320),(511,1170,320,320),(762,1130,320,320)]}
            if len(cen)>1 and not rec: rec=cen[1:2]; boxes={1:[(720,1110,420,520)]}
        else:
            boxes={1:[(511,890,720,880)],2:[(300,870,400,640),(722,900,400,640)],3:[(290,700,400,420),(732,820,400,420),(450,1160,400,360)]}
        n=min(3,len(rec))
        for i,r in enumerate(rec[:3]):
            cx,cy,bw,bh=boxes[n][i]
            st=(0 if (first and i==0) else 0.15+0.45*i)
            e=1 if (first and i==0) else ease((dt-st)/0.4)
            if e<=0: continue
            key=(r,bw,bh)
            if key not in SCN:
                src=load(r)
                if r.startswith('KIT:'): src=sticker(fit_w(src,int(min(bw,bh)*0.7)))
                s_=min(bw/src.width,bh/src.height); src=src.resize((max(1,int(src.width*s_)),max(1,int(src.height*s_))),Image.LANCZOS)
                SCN[key]=src.rotate([-4,3,-2][i],expand=True,resample=Image.BICUBIC)
            src=SCN[key]; zz=1+0.04*(dt/D)
            src2=src.resize((int(src.width*zz),int(src.height*zz)),Image.BILINEAR)
            dy=(1-e)*500
            paste_center(im,src2,cx,cy+dy)
        # marcador decorativo
        mk=DECOR[ci%len(DECOR)]
        fr=0 if dt<0.7 else min(1,(dt-0.7)/0.45)
        if fr>0 and not first:
            el=MK.setdefault(mk,fit_w(load(mk),240)); paste_center(im,revelar(el,fr),790,530)
        # título
        T=TIT[ci]
        hook_on=(HOOK is not None and t<T_HOOK+0.2)
        if hook_on and ci==0: T=None
        if T is not None:
            fr=1 if first else ease(dt/0.3)
            im.alpha_composite(revelar(T,fr),(X0-4,Y0+64))
        im.alpha_composite(ETQ,(X0,Y0+6)); im.alpha_composite(MARCA,(X1-MARCA.width,Y0))
        if hook_on:
            al=1.0 if t<T_HOOK else max(0,1-(t-T_HOOK)/0.2)
            if al>=1:
                im.alpha_composite(BANDA); im.alpha_composite(HOOK,(0,int(480-HOOK.height/2)))
            else:
                tmp=Image.new('RGBA',(W,H),(0,0,0,0)); tmp.alpha_composite(BANDA); tmp.alpha_composite(HOOK,(0,int(480-HOOK.height/2)))
                a_=tmp.getchannel('A').point(lambda v:int(v*al)); tmp.putalpha(a_); im.alpha_composite(tmp)
        # legenda
        for (a,b,txt) in CH:
            if hook_on and t<T_HOOK: break
            if a<=t<b+0.05:
                if txt not in LEG: LEG[txt]=legenda_img(txt)
                L=LEG[txt]; im.alpha_composite(L,(int(LEG_CX-L.width/2),int(Y1-L.height-6)))
                break
    im.alpha_composite(textura); im.alpha_composite(grao)
    d=ImageDraw.Draw(im); d.rectangle((0,H-10,int(W*t/TOTAL),H),fill=CORRGB+(255,))
    return im.convert('RGB')
if only:
    for tt in only: frame(tt).save(f'{out}_t{tt:05.1f}.png')
    sys.exit()
n=int(TOTAL*FPS)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-i',sys.argv[6] if len(sys.argv)>6 else out+'.wav','-c:v','libx264','-preset','veryfast','-crf','20','-pix_fmt','yuv420p',
   '-c:a','aac','-b:a','192k','-af','apad','-shortest','-movflags','+faststart',out+'.mp4'],stdin=subprocess.PIPE)
for i in range(n):
    p.stdin.write(frame(i/FPS).tobytes())
    if i%300==0: print(i,'/',n,flush=True)
p.stdin.close(); p.wait(); print('ok')
