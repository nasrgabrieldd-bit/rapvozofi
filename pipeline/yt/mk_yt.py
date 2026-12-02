import json, os, re, sys, glob
sys.path.insert(0,'/home/claude/rv'); sys.path.insert(0,'/home/claude/rv/lote1b')
from mk import tts2, frases
COR={'raiz':'#F2B705','por_tras_da_faixa':'#E93335','voce_sabia':'#2F80ED','quebrada_que_transforma':'#27AE60','do_bronx_pro_mundo':'#E93335','mulheres_no_mic':'#E84393'}
IMG_REELS='/home/claude/entrega3/'; IMG_YT=os.environ.get('IMG_YT','/home/claude/entrega_yt_img/rapvoz_youtube/')
def img(n):
    if n.startswith('KIT:'): return n
    v,s=n.split('/'); base=IMG_YT if v.startswith('yt_') else ('/home/claude/entrega_codex/rv_raiz_001/' if v=='rv_raiz_001' else IMG_REELS)
    fs=sorted(glob.glob(base+v+'/imagens/'+s+'*.png'))
    if not fs: return None
    return v+'/'+os.path.basename(fs[0])[:-4]
def VY(vid,quadro,cenas,post,titulo,gancho,fontes,cor=None,extra=None):
    from ttsmap import QMAP
    out=[]; falt=[]
    for cap,tit,ims,txt in cenas:
        fs=frases(txt); r=[img(i) for i in ims]
        falt+=[i for i,x in zip(ims,r) if x is None]; r=[x for x in r if x]
        out.append({'capitulo':cap,'fala':fs,'tts':[tts2(f) for f in fs],'titulo':tit,'imgs':r})
    q={k:v for k,v in QMAP.values()} if False else None
    d={'id':vid,'quadro':quadro,'cor':cor or [c for k,(qq,c) in QMAP.items() if qq==quadro][0],'titulo_video':titulo,'gancho':gancho,
       'cenas':out,'post':post,'fontes':fontes,'outro':10}
    d.update(extra or {})
    w=sum(len(f.split()) for c in out for f in c['fala'])
    os.makedirs('/home/claude/rv/roteiros_yt',exist_ok=True)
    json.dump(d,open(f'/home/claude/rv/roteiros_yt/{vid}.json','w'),ensure_ascii=False,indent=1)
    print(vid,'palavras',w,'cenas',len(out),'capítulos',sum(1 for c in out if c['capitulo']),'| imagens ainda faltando:',len(falt))
