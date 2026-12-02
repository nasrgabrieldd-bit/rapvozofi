# Render horizontal 1920x1080 para os vídeos longos do YouTube (RapVoz).
# uso: python3 render_yt.py roteiro.json tempos.json saida_sem_ext [t1,t2,...] [audio.wav]
# Margens: nada de texto nos 90 px de cima nem nos 120 px de baixo (controles do player).
import json, sys, subprocess, os, random, itertools
sys.path.insert(0,'/home/claude/rv/leg'); from legendas import blocos, quebra_linhas
from PIL import Image, ImageDraw, ImageFont, ImageEnhance
KIT='/home/claude/kit_rapvoz/rapvoz_identidade/'
IMG_REELS='/home/claude/entrega3'
IMG_YT=os.environ.get('IMG_YT','/home/claude/entrega_yt_img/rapvoz_youtube')
F_ANTON='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
F_MONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
F_BEBAS=os.path.expanduser('~/.fonts/BebasNeue-Regular.ttf')
W,H=1920,1080; FPS=30
TOP,BOT=100,955          # faixa segura para texto
rot=json.load(open(sys.argv[1])); tempos=json.load(open(sys.argv[2])); out=sys.argv[3]
only=[float(x) for x in sys.argv[4].split(',')] if len(sys.argv)>4 and sys.argv[4] else None
AUDIO=sys.argv[5] if len(sys.argv)>5 else out+'.wav'
Q=rot['quadro']; COR=rot['cor']
def hexrgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
CORRGB=hexrgb(COR)
TXTCOR=(11,13,14,255) if (0.299*CORRGB[0]+0.587*CORRGB[1]+0.114*CORRGB[2])>140 else (255,255,255,255)
CREME=(244,235,221)
def mont(sz,wght=800):
    f=ImageFont.truetype(F_MONT,sz)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f
def cover(im,w,h):
    s=max(w/im.width,h/im.height); im=im.resize((int(im.width*s)+1,int(im.height*s)+1),Image.LANCZOS)
    x=(im.width-w)//2; y=(im.height-h)//2; return im.crop((x,y,x+w,y+h))
cache={}
def load(name):
    if name in cache: return cache[name]
    if name.startswith('KIT:'):
        q,n=name[4:].split('/'); p=KIT+q+'/elementos/'+n+'.png'
    else:
        v,n=name.split('/'); base=IMG_YT if v.startswith('yt_') else ('/home/claude/entrega_codex/rv_raiz_001' if v=='rv_raiz_001' else IMG_REELS)
        p=os.path.join(base,v,'imagens',n+'.png')
    im=Image.open(p).convert('RGBA'); cache[name]=im; return im
def fit(im,bw,bh):
    s=min(bw/im.width,bh/im.height); return im.resize((max(1,int(im.width*s)),max(1,int(im.height*s))),Image.LANCZOS)
FBX='/home/claude/entrega2/rv_bronx_001/imagens/bx_fundo_corrigido.png'
fundo=Image.open(FBX if Q=='do_bronx_pro_mundo' else KIT+Q+'/fundo_01.png').convert('RGBA')
fundo=cover(fundo,W,H)
fundo=ImageEnhance.Color(fundo).enhance(float(os.environ.get('FUNDO_SAT','0.6')))
fundo.alpha_composite(Image.new('RGBA',(W,H),(8,8,10,int(255*0.5))))
grao=cover(Image.open(KIT+'_comum/grao_overlay.png').convert('RGBA'),W,H)
textura=cover(Image.open(KIT+Q+'/textura_overlay.png').convert('RGBA'),W,H)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
def _bal(words,f,maxw,maxl=3):
    n=len(words)
    for nl in range(1,maxl+1):
        best=None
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
def caixa_titulo(txt,maxw=640):
    if not txt: return None
    words=txt.split(); sz=70
    while True:
        f=ImageFont.truetype(F_ANTON,sz); lines=_bal(words,f,maxw-40)
        if lines or sz<=40: break
        sz-=6
    if not lines: lines=[txt]
    lh=int(f.size*1.08); bw=int(max(f.getlength(l) for l in lines))+40; bh=lh*len(lines)+26
    im=Image.new('RGBA',(bw+10,bh+10),(0,0,0,0)); d=ImageDraw.Draw(im)
    random.seed(len(txt)); pts=[]
    for x in range(0,bw+1,18): pts.append((x,random.randint(0,6)))
    for y in range(0,bh+1,18): pts.append((bw-random.randint(0,6),y))
    for x in range(bw,-1,-18): pts.append((x,bh-random.randint(0,6)))
    for y in range(bh,-1,-18): pts.append((random.randint(0,6),y))
    d.polygon([(p[0]+5,p[1]+5) for p in pts],fill=(10,10,10,200)); d.polygon(pts,fill=CORRGB+(255,))
    y=10
    for l in lines: d.text((20,y),l,font=f,fill=TXTCOR); y+=lh
    return im
LEG_MAXW=1300; LEG_F=mont(46,800)
def legenda_img(txt):
    lines=quebra_linhas(txt.split(),LEG_F.getlength,LEG_MAXW)[0] or [txt]
    lh=58; bw=int(max(LEG_F.getlength(l) for l in lines))+50; bh=lh*len(lines)+26
    im=Image.new('RGBA',(bw,bh),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rounded_rectangle((0,0,bw-1,bh-1),radius=14,fill=CREME+(245,))
    y=11
    for l in lines: d.text(((bw-LEG_F.getlength(l))/2,y),l,font=LEG_F,fill=(11,13,14,255)); y+=lh
    return im
def marca_rapvoz():
    f=ImageFont.truetype(F_ANTON,40); txt='RAPVOZ'
    w=int(f.getlength(txt))+28; im=Image.new('RGBA',(w,58),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.rectangle((0,0,w-1,57),fill=(11,13,14,235)); d.text((14,4),txt,font=f,fill=(CORRGB if TXTCOR[0]<128 else CREME)+(255,))
    return im
MARCA=marca_rapvoz()
NOMEQ={'raiz':'RAIZ','por_tras_da_faixa':'POR TRÁS DA FAIXA','voce_sabia':'VOCÊ SABIA?','quebrada_que_transforma':'QUEBRADA QUE TRANSFORMA','do_bronx_pro_mundo':'DO BRONX PRO MUNDO','mulheres_no_mic':'MULHERES NO MIC'}
def etiqueta_quadro():
    f=ImageFont.truetype(F_BEBAS,50); txt=NOMEQ.get(Q,Q.upper()); w=int(f.getlength(txt))+36
    im=Image.new('RGBA',(w,58),(0,0,0,0)); d=ImageDraw.Draw(im)
    d.polygon([(0,3),(w,0),(w-6,58),(4,55)],fill=CREME+(250,)); d.text((18,3),txt,font=f,fill=(11,13,14,255))
    return im
ETQ=etiqueta_quadro()
def chunks(frase):
    parts=blocos(frase['texto'],LEG_F.getlength,LEG_MAXW)
    tot=sum(len(p) for p in parts); t=frase['ini']; res=[]
    for p in parts:
        d=(frase['fim']-frase['ini'])*len(p)/tot; res.append((t,t+d,p)); t+=d
    return res
CH=[]
for c in tempos['cenas']:
    for fr in c['frases']: CH+=chunks(fr)
LEG={}
TIT=[caixa_titulo(c.get('titulo',''),780) for c in rot['cenas']]
# capítulos
def cap_img(num,txt):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for y in range(300,780):
        a=int(225*min(1,(y-300)/60)*min(1,(780-y)/60)); d.line((0,y,W,y),fill=(6,6,8,a))
    fb=ImageFont.truetype(F_BEBAS,64); s=f'CAPÍTULO {num}'
    d.text(((W-fb.getlength(s))/2,350),s,font=fb,fill=CORRGB+(255,))
    words=txt.upper().split(); f=None
    for sz in range(130,70,-6):
        f=ImageFont.truetype(F_ANTON,sz); ls=_bal(words,f,1500,2)
        if ls: break
    ls=ls or [txt.upper()]; y=430
    for l in ls:
        x=(W-f.getlength(l))/2; d.text((x+5,y+6),l,font=f,fill=(0,0,0,200)); d.text((x,y),l,font=f,fill=(255,255,255,255)); y+=int(f.size*1.05)
    return im
CAPS={}; n_cap=0
for i,c in enumerate(rot['cenas']):
    if c.get('capitulo'): n_cap+=1; CAPS[i]=cap_img(n_cap,c['capitulo'])
T_CAP=2.6
# gancho de abertura
GANCHO=(rot.get('gancho') or '').strip()
_f0=tempos['cenas'][0]['frases'][0]['fim']
T_HOOK=min(4.0,max(1.8,_f0)) if GANCHO else 0
def hook_img(txt):
    words=txt.upper().split(); f=None; lines=None
    for sz in range(150,80,-6):
        f=ImageFont.truetype(F_ANTON,sz); lines=_bal(words,f,1600,2)
        if lines: break
    lines=lines or [txt.upper()]; lh=int(f.size*1.06); th=lh*len(lines)
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    for y in range(200,900):
        a=int(215*min(1,(y-200)/80)*min(1,(900-y)/80)); d.line((0,y,W,y),fill=(6,6,8,a))
    y=int(540-th/2-10)
    for l in lines:
        x=(W-f.getlength(l))/2; d.text((x+5,y+6),l,font=f,fill=(0,0,0,200)); d.text((x,y),l,font=f,fill=(255,255,255,255)); y+=lh
    wmax=max(f.getlength(l) for l in lines); d.rectangle(((W-wmax)/2,y+14,(W+wmax)/2,y+28),fill=CORRGB+(255,))
    return im
HOOK=hook_img(GANCHO) if GANCHO else None
# tela final (para os elementos de tela final do YouTube): sem pedir para seguir
OUTRO=float(rot.get('outro',12))
def outro_img():
    im=fundo.copy(); d=ImageDraw.Draw(im)
    f=ImageFont.truetype(F_ANTON,84); s=rot.get('outro_texto','ASSISTA TAMBÉM')
    d.text(((W-f.getlength(s))/2,150),s,font=f,fill=(255,255,255,255))
    d.rectangle(((W-f.getlength(s))/2,262,(W+f.getlength(s))/2,274),fill=CORRGB+(255,))
    im.alpha_composite(ETQ,(90,TOP)); im.alpha_composite(MARCA,(W-90-MARCA.width,TOP))
    return im
OUTRO_IMG=outro_img()
TOTAL=tempos['duracao']+OUTRO
def paste_center(base,im,cx,cy,alpha=1.0):
    if alpha<1:
        a=im.getchannel('A').point(lambda v:int(v*alpha)); im=im.copy(); im.putalpha(a)
    base.alpha_composite(im,(int(cx-im.width/2),int(cy-im.height/2)))
def revelar(im,frac):
    if frac>=1: return im
    w=max(1,int(im.width*frac)); o=Image.new('RGBA',im.size,(0,0,0,0)); o.paste(im.crop((0,0,w,im.height)),(0,0)); return o
SC={}
def prep(name,bw,bh,rotg=0):
    k=(name,bw,bh,rotg)
    if k not in SC:
        im=fit(load(name),bw,bh)
        SC[k]=im.rotate(rotg,expand=True,resample=Image.BICUBIC) if rotg else im
    return SC[k]
DQ={'raiz':['seta_01','estrela','sublinhado','seta_02'],'por_tras_da_faixa':['seta_01','estrela','sublinhado','seta_02'],'voce_sabia':['interrogacao','raio','exclamacao','estrela'],'quebrada_que_transforma':['seta_01','estrela','sublinhado','seta_02'],'do_bronx_pro_mundo':['coroa_vermelha_1','seta_01','estrela','coroa_vermelha_2'],'mulheres_no_mic':['estrela_giz','microfone_giz','seta_01','estrela']}
DECOR=['KIT:'+Q+'/'+x for x in DQ[Q] if os.path.exists(KIT+Q+'/elementos/'+x+'.png')]
def frame(t):
    if t>=tempos['duracao']:
        im=OUTRO_IMG.copy()
    else:
        ci=max(i for i,c in enumerate(tempos['cenas']) if c['ini']<=t or i==0)
        c=rot['cenas'][ci]; tc=tempos['cenas'][ci]; dt=t-tc['ini']; D=max(0.1,tc['fim']-tc['ini'])
        first=(ci==0); lado=c.get('lado', 'e' if ci%2==0 else 'd')
        im=fundo.copy(); imgs=c['imgs']
        main=imgs[0] if imgs else None; side=imgs[1:3]
        mx=650 if lado=='e' else 1270; sx=1460 if lado=='e' else 460
        if main:
            bw,bh=(1100,760) if side else (1500,800)
            if not side:
                mx=960
                if load(main).height>load(main).width: mx=1240 if lado=='e' else 680
            src=prep(main,bw,bh); z=1.0+0.05*(dt/D)
            s2=src.resize((int(src.width*z),int(src.height*z)),Image.BILINEAR)
            e=1 if first else ease(dt/0.4)
            paste_center(im,s2,mx,560+(1-e)*60,alpha=e)
        for i,r in enumerate(side):
            st=0.5+0.6*i; e=ease((dt-st)/0.4)
            if e<=0: continue
            bh_=560 if len(side)==1 else 380
            src=prep(r,560,bh_,[-4,3][i])
            cy=600 if len(side)==1 else [430,760][i]
            paste_center(im,src,sx,cy+(1-e)*400)
        if DECOR and not first and dt>0.8 and c.get('decor',True):
            el=SC.setdefault(DECOR[ci%len(DECOR)],fit(load(DECOR[ci%len(DECOR)]),200,200))
            paste_center(im,revelar(el,min(1,(dt-0.8)/0.45)),sx if side else 1700,250)
        T=TIT[ci]
        hook_on=(HOOK is not None and t<T_HOOK+0.2)
        if ci in CAPS and dt<T_CAP: T=None
        if T is not None and not (hook_on and first):
            fr=1 if first else ease(dt/0.3)
            portrait_solo=(not side and main and load(main).height>load(main).width)
            if portrait_solo: tx=90 if lado=='e' else W-90-T.width
            else: tx=90 if lado=='d' or not side else W-90-T.width
            im.alpha_composite(revelar(T,fr),(tx,TOP+74))
        im.alpha_composite(ETQ,(90,TOP)); im.alpha_composite(MARCA,(W-90-MARCA.width,TOP))
        if ci in CAPS and dt<T_CAP:
            al=min(1,dt/0.25,(T_CAP-dt)/0.3)
            cp=CAPS[ci]
            if al<1:
                cp=cp.copy(); cp.putalpha(cp.getchannel('A').point(lambda v:int(v*al)))
            im.alpha_composite(cp)
        if hook_on:
            al=1.0 if t<T_HOOK else max(0,1-(t-T_HOOK)/0.2)
            hp=HOOK
            if al<1: hp=HOOK.copy(); hp.putalpha(hp.getchannel('A').point(lambda v:int(v*al)))
            im.alpha_composite(hp)
        if not (hook_on and t<T_HOOK):
            for (a,b,txt) in CH:
                if a<=t<b+0.05:
                    if txt not in LEG: LEG[txt]=legenda_img(txt)
                    L=LEG[txt]; im.alpha_composite(L,(int(W/2-L.width/2),int(BOT-L.height)))
                    break
    im.alpha_composite(textura); im.alpha_composite(grao)
    d=ImageDraw.Draw(im); d.rectangle((0,H-8,int(W*min(1,t/tempos['duracao'])),H),fill=CORRGB+(255,))
    return im.convert('RGB')
if only:
    for tt in only: frame(tt).save(f'{out}_t{tt:06.1f}.png')
    sys.exit()
n=int(TOTAL*FPS)
p=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-',
   '-i',AUDIO,'-c:v','libx264','-preset','veryfast','-crf','21','-pix_fmt','yuv420p',
   '-c:a','aac','-b:a','192k','-af','apad','-shortest','-movflags','+faststart',out+'.mp4'],stdin=subprocess.PIPE)
for i in range(n):
    p.stdin.write(frame(i/FPS).tobytes())
    if i%900==0: print(i,'/',n,flush=True)
p.stdin.close(); p.wait(); print('ok')
