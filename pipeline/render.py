import json, sys, math, subprocess, os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
KIT='/home/claude/kit_rapvoz/rapvoz_identidade/'
F_ANTON='/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'
F_MONT='/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf'
F_BEBAS=os.path.expanduser('~/.fonts/BebasNeue-Regular.ttf')
F_MARK=os.path.expanduser('~/.fonts/PermanentMarker-Regular.ttf')
W,H=1080,1920; FPS=30
X0,X1,Y0,Y1=92,930,260,1400
rot=json.load(open(sys.argv[1])); tempos=json.load(open(sys.argv[2])); imgdir=sys.argv[3]; out=sys.argv[4]
only=[float(x) for x in sys.argv[5].split(',')] if len(sys.argv)>5 else None
Q=rot['quadro']; COR=rot['cor']
def hexrgb(h): h=h.lstrip('#'); return tuple(int(h[i:i+2],16) for i in (0,2,4))
CORRGB=hexrgb(COR)
def mont(sz,wght=800):
    f=ImageFont.truetype(F_MONT,sz)
    try: f.set_variation_by_axes([wght])
    except Exception: pass
    return f
cache={}
def load(name):
    if name in cache: return cache[name]
    if name.startswith('KIT:'):
        n=name[4:]
        p={'microfone':KIT+'voce_sabia/elementos/recorte_microfone.png'}.get(n, KIT+Q+'/elementos/'+n+'.png')
    else: p=os.path.join(imgdir,name+'.png')
    im=Image.open(p).convert('RGBA'); cache[name]=im; return im
def fit_w(im,w):
    return im.resize((w,int(im.height*w/im.width)),Image.LANCZOS)
fundo=Image.open(KIT+Q+'/fundo_01.png').convert('RGBA')
from PIL import ImageEnhance
fundo=ImageEnhance.Color(fundo).enhance(0.6)
fundo.alpha_composite(Image.new('RGBA',fundo.size,(8,8,10,int(255*0.5))))
grao=Image.open(KIT+'_comum/grao_overlay.png').convert('RGBA')
textura=Image.open(KIT+Q+'/textura_overlay.png').convert('RGBA')
etq=Image.open(KIT+Q+'/etiqueta.png').convert('RGBA'); etq=etq.resize((260,45),Image.LANCZOS)
def ease(x): x=max(0,min(1,x)); return 1-(1-x)**3
# ---------- static pieces
def caixa_titulo(txt):
    if not txt: return None
    f=ImageFont.truetype(F_ANTON,72); maxw=X1-X0-40
    words=txt.split(); lines=[]; cur=''
    for w_ in words:
        tst=(cur+' '+w_).strip()
        if f.getlength(tst)<=maxw: cur=tst
        else: lines.append(cur); cur=w_
    lines.append(cur)
    while len(lines)>3 or max(f.getlength(l) for l in lines)>maxw:
        f=ImageFont.truetype(F_ANTON,f.size-6); lines=[];cur=''
        for w_ in words:
            tst=(cur+' '+w_).strip()
            if f.getlength(tst)<=maxw: cur=tst
            else: lines.append(cur); cur=w_
        lines.append(cur)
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
        d.text((20,y),l,font=f,fill=(11,13,14,255)); y+=lh
    return im
def legenda_img(txt):
    f=mont(50,800); maxw=X1-X0-60
    words=txt.split(); lines=[];cur=''
    for w_ in words:
        tst=(cur+' '+w_).strip()
        if f.getlength(tst)<=maxw: cur=tst
        else: lines.append(cur); cur=w_
    lines.append(cur)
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
    d.rectangle((0,0,w-1,57),fill=(11,13,14,235)); d.text((14,4),txt,font=f,fill=CORRGB+(255,))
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
    ws=frase['texto'].split(); n=len(ws)
    k=max(1,math.ceil(n/7)); size=math.ceil(n/k)
    parts=[' '.join(ws[i:i+size]) for i in range(0,n,size)]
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
SCN={}
for c in rot['cenas']:
    if c.get('cena'): SCN[c['cena']]=fit_w(load(c['cena']),780)
jornal=fit_w(Image.open(KIT+Q+'/elementos/jornal_vazio.png').convert('RGBA'),860) if os.path.exists(KIT+Q+'/elementos/jornal_vazio.png') else None
DUR_FONTES=float(rot.get('cauda',1.0))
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
        if c.get('cena'):
            s=SCN[c['cena']]; z=1.0+0.06*(dt/D)
            sc=s.resize((int(s.width*z),int(s.height*z)),Image.BILINEAR)
            e=1 if first else ease(dt/0.35)
            paste_center(im,sc,511,890+ (1-e)*80, alpha=e)
        elif jornal is not None:
            e=1 if first else ease(dt/0.3)
            paste_center(im,jornal.rotate(-2,expand=True,resample=Image.BICUBIC),511,880+(1-e)*60,alpha=e*0.95)
        for r in c.get('recortes',[]):
            st=r.get('t',0.12)*D if 'troca' not in c else 0
            e=ease((dt-st)/0.4)
            if e<=0: continue
            src=fit_w(load(r['img']),r['w'])
            if r['img'].startswith('KIT:'): src=sticker(src)
            src=src.rotate(r.get('rot',0),expand=True,resample=Image.BICUBIC)
            dx={'direita':600,'esquerda':-600,'baixo':0}.get(r.get('de','baixo'),0)*(1-e)
            dy=(500*(1-e)) if r.get('de')=='baixo' else 0
            paste_center(im,src,r['x']+dx,r['y']+dy)
            if c.get('fita') and e>=1:
                fita=Image.open(KIT+'por_tras_da_faixa/elementos/fita_adesiva_1.png').convert('RGBA')
                fita=fit_w(fita,220).rotate(-12,expand=True); paste_center(im,fita,r['x'],r['y']-src.height/2+20)
        if c.get('troca'):
            n=len(c['troca']); k=min(n-1,int(dt/(D/n)))
            src=fit_w(load(c['troca'][k]),620 if k!=1 else 760)
            if src.height>860: src=src.resize((int(src.width*860/src.height),860),Image.LANCZOS)
            dk=dt-k*(D/n); b=1+0.08*max(0,1-dk/0.25)
            src=src.resize((int(src.width*b),int(src.height*b)),Image.BILINEAR)
            paste_center(im,src,511,890)
        if c.get('grade'):
            pos=[(300,700),(722,700),(300,1080),(722,1080)]
            fl=ImageFont.truetype(F_ANTON,58)
            for i,(g,lab) in enumerate(zip(c['grade'],c['rotulos'])):
                tw=tempo_palavra(ci,{'DANÇA':'dança','DJ':'DJ','MC':'MC','GRAFITE':'grafite'}[lab])
                e=ease((t-tw+0.15)/0.3)
                if e<=0: continue
                src=load(g)
                if g.startswith('KIT:'): src=sticker(fit_w(src,260))
                src=fit_w(src,330) if src.width>=src.height else src.resize((int(src.width*300/src.height),300),Image.LANCZOS)
                sc=0.6+0.4*e; src=src.resize((max(1,int(src.width*sc)),max(1,int(src.height*sc))),Image.BILINEAR)
                paste_center(im,src,*pos[i])
                d=ImageDraw.Draw(im); lw=fl.getlength(lab)
                d.rectangle((pos[i][0]-lw/2-12,pos[i][1]+150,pos[i][0]+lw/2+12,pos[i][1]+225),fill=CORRGB+(int(255*e),))
                d.text((pos[i][0]-lw/2,pos[i][1]+150),lab,font=fl,fill=(11,13,14,int(255*e)))
        mk=c.get('marca')
        if mk:
            fr=0 if dt<0.6 else min(1,(dt-0.6)/0.45)
            if fr>0:
                if mk=='circulo': el=fit_w(load('KIT:circulo'),520); el=revelar(el,fr); paste_center(im,el,560,900)
                elif mk=='estrela': el=fit_w(load('KIT:estrela'),170); el=revelar(el,fr); paste_center(im,el,780,560)
                elif mk=='seta': el=fit_w(load('KIT:seta_01'),360).rotate(-30,expand=True); el=revelar(el,fr); paste_center(im,el,700,700)
        if c.get('carimbo'):
            tw=tc['ini']+D*0.55; e=(t-tw)/0.18
            if e>0:
                sc=1.6-0.6*min(1,e); el=fit_w(load('KIT:carimbo_arquivo'),int(420*sc)).rotate(-12,expand=True)
                paste_center(im,el,560,1020,alpha=min(1,e*1.5))
        if c.get('final'):
            f=ImageFont.truetype(F_ANTON,120); e=ease((dt-0.3)/0.5)
            if e>0:
                txt='RAPVOZ'; tw_=f.getlength(txt); box=Image.new('RGBA',(int(tw_)+60,170),(11,13,14,240)); dd=ImageDraw.Draw(box)
                dd.text((30,8),txt,font=f,fill=CORRGB+(255,)); paste_center(im,box,511,1110+(1-e)*60,alpha=e)
        # título
        T=TIT[ci]
        if T is not None:
            fr=1 if first else ease(dt/0.3)
            im.alpha_composite(revelar(T,fr),(X0-4,Y0+64))
        im.alpha_composite(ETQ,(X0,Y0+6)); im.alpha_composite(MARCA,(X1-MARCA.width,Y0))
        # legenda
        for (a,b,txt) in CH:
            if a<=t<b+0.05:
                if txt not in LEG: LEG[txt]=legenda_img(txt)
                L=LEG[txt]; im.alpha_composite(L,(int(511-L.width/2),int(Y1-L.height-6)))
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
