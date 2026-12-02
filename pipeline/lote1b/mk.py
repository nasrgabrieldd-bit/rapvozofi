import json, os, re, sys, glob
sys.path.insert(0,'/home/claude/rv'); from ttsmap import tts, QMAP
from PIL import Image
IMG='/home/claude/entrega3/'
EXTRA=[(r'\band the Furious Five\b','end de Fiúrious Fáiv'),(r'\bMelle Mel\b','Méli Mél'),(r'\bDuke Bootee\b','Diúk Butí'),(r'\bSharylaine\b','Charilêine'),(r'\bCity Lee\b','Síti Lí'),(r'\bTasha e Tracie\b','Tácha e Trêici'),
(r'\bZimbabwe Records\b','Zimbábue Récords'),(r'\bZimbabwe\b','Zimbábue'),(r'\bDouglas Din\b','Dáglas Dín'),(r'\bGrandmaster Flash\b','Grândméster Flésh'),(r'\bSugar Hill\b','Chúgar Ril'),
(r'\bThe Message\b','De Méssedj'),(r'\bZulu Nation\b','Zúlu Nêichon'),(r'\bb-boys\b','bi-bóis'),(r'\bb-girls\b','bi-gârls'),(r'\bMano a Mano\b','Mano a Mano'),(r'\bVida Loka\b','Vida Lóca'),
(r'\bEdi Rock\b','Édi Róck'),(r'\bIce Blue\b','Áice Blú'),(r'\bKL Jay\b','Cá Éle Djêi'),(r'\bMano Brown\b','Mano Bráun'),(r'\bBrown\b','Bráun'),
(r'\bSugarhill Gang\b','Chúgar Ril Guéng'),(r'\bSugar Hill Records\b','Chúgar Ril Récords'),(r'\bSylvia Robinson\b','Sílvia Róbinson'),(r'\bBig Bank Hank\b','Big Bénk Rénk'),
(r'\bMaster Gee\b','Méster Dji'),(r'\bWonder Mike\b','Uânder Máik'),(r'\bGood Times\b','Gud Táims'),(r'\bChic\b','Chíque'),(r'\bNile Rodgers\b','Náil Rádjers'),
(r'\bBernard Edwards\b','Bérnard Éduards'),(r'\bBillboard\b','Bílbórd'),(r'\bTop 40\b','Tóp quarenta'),(r'\bFatback Band\b','Fétbéck Bénd'),(r'\bKing Tim III\b','King Tim Terceiro'),
(r'\bEnglewood\b','Ínglüud'),(r'\bKeith Cowboy\b','Kíf Cáubói'),(r'\bCowboy\b','Cáubói'),(r'\bGrandmaster Flash and the Furious Five\b','Grândméster Flésh end de Fiúrious Fáiv'),
(r'\bLovebug Starski\b','Lóvbâg Stárski'),(r'\bDJ Hollywood\b','di-djêi Rólivud'),(r'\bKid Creole\b','Kid Criôul'),(r'\bAfrika Bambaataa\b','África Bambatá'),(r'\bhip hoppers\b','rip rópers'),
(r'\bDina Di\b','Dína Dí'),(r'\bDJ OG\b','di-djêi ô djí'),(r'\bTum\b','Tum'),(r'\bHutúz\b','Rutúz'),(r'\bDoodle\b','Dúdou'),(r'\bGoogle\b','Gúgol'),
(r'\bJocenir\b','Jocenír'),(r'\bCarandiru\b','Carandirú'),(r'\bCanhema\b','Canhêma'),(r'\bNelson Triunfo\b','Nélson Triunfo'),(r'\bbreaking\b','brêiquin'),(r'\bscratch\b','iscrétch'),
(r'\bdisco rap\b','dísco rép'),(r'\bdisco\b','dísco'),(r'\bFio da Navalha\b','Fio da Navalha'),(r'\bRacionais MC\'s\b','Racionais emecês'),
]
from pron import P as PRON
def tts2(s):
    for a,b in PRON: s=re.sub(a,b,s)
    for a,b in EXTRA: s=re.sub(a,b,s)
    return tts(s)
def frases(txt):
    p=re.split(r'(?<=[.?!:])\s+(?=[A-ZÀ-Ú0-9"“])',txt.strip()); return [x.strip() for x in p if x.strip()]
def img(vid,short):
    if short.startswith('KIT:'): return short
    fs=sorted(glob.glob(IMG+vid+'/imagens/'+short+'*.png')); assert fs,(vid,short)
    return vid+'/'+os.path.basename(fs[0])[:-4]
def V(vid,loop,cenas,post,titulo='',gancho=''):
    q,cor=QMAP[vid.split('_')[1]]; out=[]
    for tit,ims,txt in cenas:
        fs=frases(txt); out.append({'fala':fs,'tts':[tts2(f) for f in fs],'titulo':tit,'imgs':[img(vid,i) for i in ims]})
    d={'id':vid,'quadro':q,'cor':cor,'loop':loop,'titulo_video':titulo,'gancho':gancho,'cenas':out,'post':post}
    w=sum(len(f.split()) for c in out for f in c['fala'])
    first=len(out[0]['fala'][0].split())
    json.dump(d,open(f'/home/claude/rv/roteiros/{vid}.json','w'),ensure_ascii=False,indent=1)
    print(vid,'palavras',w,'1a frase',first,'cenas',len(out))
