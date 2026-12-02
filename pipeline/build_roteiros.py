import re, json, os, glob
from PIL import Image
QMAP={'raiz':('raiz','#FFD500'),'faixa':('por_tras_da_faixa','#E93335'),'sabia':('voce_sabia','#32E65A'),
'quebrada':('quebrada_que_transforma','#0057FF'),'bronx':('do_bronx_pro_mundo','#E53935'),'mulheres':('mulheres_no_mic','#7C3AED')}
KIT='/home/claude/kit_rapvoz/rapvoz_identidade/'
IMG='/home/claude/entrega2/'
LOOPS={'rv_sabia_001','rv_bronx_001','rv_sabia_002','rv_bronx_002','rv_mulheres_003'}
TTS=[(r'\bhip[- ]hop\b','rip róp'),(r'\bRapVoz\b','Répi Vóz'),(r"\bMC's\b",'emecês'),(r'\bMCs\b','emecês'),(r'\bMC\b','emecê'),
(r'\bDJs?\b','di-djêi'),(r'\bbreaking\b','brêiquin'),(r'\bbreaks?\b','brêiqui'),(r'\bB-Boy\b','bi-bói'),(r'\bB-Girl\b','bi-gârl'),
(r'\brappers\b','répers'),(r'\brapper\b','répper'),(r"\bRapper's Delight\b",'Répers Dilait'),(r'\brap\b','rép'),(r'\bRap\b','Rép'),
(r'\bKendrick Lamar\b','Kéndrick Lamár'),(r'\bDAMN\.','Dém.'),(r'\bPulitzer\b','Púlitzer'),(r'\bCompton\b','Cómpton'),(r'\bGrammys?\b','Grémis'),
(r'\bThe Miseducation of Lauryn Hill\b','De Misedjiukêichon óv Lórin Ril'),(r'\bLauryn Hill\b','Lórin Ril'),(r'\bLauryn\b','Lórin'),(r'\bFugees\b','Fudjís'),
(r'\bMissy Elliott\b','Míssi Éliot'),(r'\bMissy\b','Míssi'),(r'\bPortsmouth\b','Pórtsmuf'),(r'\bBarclays Center\b','Bárcleis Cênter'),(r'\bBrooklyn\b','Brúclin'),
(r'\bQueen Latifah\b','Cuín Latífa'),(r'\bTimbaland\b','Tímbalend'),(r'\bGet Ur Freak On\b','Guét iór Frík Ón'),(r'\bThe Rain\b','De Rêin'),
(r'\bWillie Nelson\b','Uíli Nélson'),(r'\bSheryl Crow\b','Chéril Crôu'),(r'\bKate Bush\b','Kêit Búch'),(r'\bRock and Roll\b','Róck end Rôl'),
(r'\bHall da Fama\b','Ról da Fama'),(r'\bPlace de la Concorde\b','Plás de la Concórd'),(r'\bPhil Wizard\b','Fil Uízard'),(r'\bPhilip\b','Fílip'),
(r'\bDany Dann\b','Dâni Dan'),(r'\bLos Angeles\b','Los Ândjeles'),(r'\bSugarhill Gang\b','Chúgar Ril Guéng'),(r'\bSedgwick Avenue\b','Sédjuik Évenu'),
(r'\bCindy Campbell\b','Cíndi Câmbel'),(r'\bCindy\b','Cíndi'),(r'\bClive Campbell\b','Cláiv Câmbel'),(r'\bKool Herc\b','Kúl Rérc'),(r'\bHerc\b','Rérc'),
(r'\bCoke La Rock\b','Côuk La Róck'),(r'\brhythm and poetry\b','rídam end pôuetri'),(r'\bBelchior\b','Belquiór'),(r'\bPabllo Vittar\b','Pablo Vitar'),
(r'\bAmarElo\b','Amarelo'),(r'\bVL 2\b','vê éle dois'),(r'\bCUFA\b','Cúfa'),(r'\bAthayde\b','Ataíde'),(r'\bMV Bill\b','eme vê Bil'),
(r'\bNega Gizza\b','Nêga Guíza'),(r'\bNegra Li\b','Nêgra Lí'),(r'\bRZO\b','érre zê ó'),(r'\bDjonga\b','Djônga'),(r'\bLiniker\b','Líniker'),
(r'\bGloria Groove\b','Glória Grúv'),(r'\bComvest\b','Comvést'),(r'\bAlphonsus\b','Alfônsus'),(r'\bGuimaraens\b','Guimarães'),(r'\bLeminski\b','Lemínski'),
(r"\bBrô\b",'Brô'),(r'\bKaiowá\b','Caiouá'),(r'\bAlok\b','Alóqui'),(r'\bKelvin\b','Kélvin'),(r'\bCharlie\b','Chárli'),(r'\bRock in Rio\b','Róck in Ríu'),
(r'\bSunset\b','Sânset'),(r'\bMC Jack\b','emecê Djék'),(r'\bBlack\b','Bléc'),(r'\bFunk\b','Fânqui'),(r'\bthe Rapper\b','de Répper'),
(r'\bVictor Montalvo\b','Víctor Montalvo'),(r'\bB-Boy Victor\b','bi-bói Víctor'),(r'\bmixtape\b','mikstêip'),(r'\bsample\b','sêmpou'),
(r'\bJogos Olímpicos\b','Jogos Olímpicos'),(r'\bShow\b','Chou'),(r'\bTata\b','Tata'),(r'\bNova Jersey\b','Nova Djérsei'),
]
def tts(s):
    for a,b in TTS: s=re.sub(a,b,s)
    s=s.replace('"','').replace('“','').replace('”','')
    return s
def frases(txt):
    p=re.split(r'(?<=[.?!:])\s+(?=[A-ZÀ-Ú0-9"“])',txt.strip())
    return [x.strip() for x in p if x.strip()]
def kitlist(q): return [os.path.basename(f)[:-4] for f in glob.glob(KIT+q+'/elementos/*.png')]
def resolve(cell,vid,q):
    names=[]
    files={os.path.basename(f)[:-4] for f in glob.glob(IMG+vid+'/imagens/*.png')}
    toks=re.findall(r'[a-z0-9_]+(?:/[a-z0-9_]+)*',cell.lower())
    for t in toks:
        base=t.split('/')[-1]
        if base in files: names.append(vid+'/'+base)
        elif 'c06_cena do vídeo 1' in cell and base=='c06_cena': pass
        elif base in kitlist(q): names.append('KIT:'+q+'/'+base)
        elif base in kitlist('voce_sabia') and 'kit' in cell: names.append('KIT:voce_sabia/'+base)
    if 'toca_discos_01 e 02' in cell: names.append('KIT:'+q+'/recorte_toca_discos_02')
    if 'lâmpada do kit' in cell: names.append('KIT:voce_sabia/lampada')
    if 'c06_cena do vídeo 1' in cell: names.insert(0,'RAIZ001/c06_cena')
    if 'linha do tempo' in cell and q=='por_tras_da_faixa': names.append('KIT:'+q+'/seta_01')
    seen=[];[seen.append(n) for n in names if n not in seen]
    return seen
def parse_table(lines):
    rows=[]
    for l in lines:
        c=[x.strip() for x in l.strip().strip('|').split('|')]
        if len(c)>=5 and re.match(r'\d',c[0]): rows.append(c)
    return rows
CORTA=[' Segue o RapVoz pra próxima história.',' Segue o RapVoz.',' Segue o RapVoz pra próxima história']
def build(vid,rows,post,titulo_video):
    k=vid.split('_')[1]; q,cor=QMAP[k]; cenas=[]; prev=None
    for c in rows:
        narr=c[1]
        if narr.startswith('(sem'): continue
        for x in CORTA: narr=narr.replace(x,'')
        narr=narr.strip()
        if not narr: continue
        imgs=resolve(c[3],vid,q)
        imgs=[i for i in imgs if not any(s in i for s in ['capa_base','fundo_01'])]
        if not imgs: imgs=prev or []
        prev=imgs
        tit=c[2].strip()
        if tit in ('—','-','(sem texto)'): tit=''
        fs=frases(narr)
        cenas.append({'fala':fs,'tts':[tts(f) for f in fs],'titulo':tit.upper() if tit else '','imgs':imgs})
    if not cenas[-1]['imgs'] or vid in LOOPS: cenas[-1]['imgs']=cenas[0]['imgs']
    return {'id':vid,'quadro':q,'cor':cor,'loop':vid in LOOPS,'titulo_video':titulo_video,'cenas':cenas,'post':post}
out={}
# testes
T=open('/home/claude/testes_roteiros.txt').read().split('##### ')[1:]
for sec in T:
    vid=sec.split('\n')[0].strip(); L=sec.split('\n')
    i=[n for n,l in enumerate(L) if l.startswith('Tempo |')][0]
    rows=parse_table([l if l.startswith('|') else '|'+l+'|' for l in L[i+1:] if l and not l.startswith('---') and not l.startswith('POST')])
    post=sec.split('POST: ')[1].strip()
    out[vid]=build(vid,rows,post,'')
# lote 1
md=open('/home/claude/rapvoz_lote/rapvoz_codex_pedido_completo.md').read()
for m in re.finditer(r'^### (rv_\w+) — (.+)$',md,re.M):
    vid=m.group(1)
    if vid not in ['rv_raiz_002','rv_faixa_002','rv_sabia_002','rv_quebrada_002','rv_bronx_002','rv_mulheres_002','rv_sabia_003','rv_raiz_003','rv_mulheres_003']: continue
    sec=md[m.end():md.find('\n### ',m.end())]
    if '**Roteiro**' not in sec: continue
    rot=sec.split('**Roteiro**')[1].split('**Texto do post**')[0]
    rows=parse_table(rot.split('\n'))
    post=sec.split('**Texto do post**')[1].split('**Pedido')[0]
    post='\n'.join(l.lstrip('> ').rstrip() for l in post.strip().split('\n') if 'Rótulo de IA' not in l)
    out[vid]=build(vid,rows,post.strip(),m.group(2))
for vid,d in out.items():
    json.dump(d,open(f'/home/claude/rv/roteiros/{vid}.json','w'),ensure_ascii=False,indent=1)
    w=sum(len(f.split()) for c in d['cenas'] for f in c['fala'])
    noimg=[i for i,c in enumerate(d['cenas']) if not c['imgs']]
    print(vid,len(d['cenas']),'cenas',w,'palavras','sem img',noimg, [len(c['imgs']) for c in d['cenas']])
