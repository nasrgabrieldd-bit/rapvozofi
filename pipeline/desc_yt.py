# Gera título, descrição (resumo + capítulos com minutagem + fontes) e tags de um longo.
# uso: python3 desc_yt.py yt_id  -> out_yt/<id>/post.json
import json, sys
v=sys.argv[1]; r=json.load(open(f'/home/claude/rv/roteiros_yt/{v}.json')); t=json.load(open(f'/home/claude/rv/out_yt/{v}/narracao_tempos.json'))
r.update(json.load(open('/home/claude/rv/yt/meta_yt.json'))[v])
def mmss(s): s=int(s); return f'{s//60}:{s%60:02d}'
caps=[('0:00','Abertura')]
for c,tc in zip(r['cenas'],t['cenas']):
    if c.get('capitulo'): caps.append((mmss(tc['ini']),c['capitulo']))
# YouTube: capítulos com pelo menos 10 s
ok=[caps[0]]
for m,n in caps[1:]:
    a=int(m.split(':')[0])*60+int(m.split(':')[1]); b=int(ok[-1][0].split(':')[0])*60+int(ok[-1][0].split(':')[1])
    if a-b>=10: ok.append((m,n))
AVISO='Imagens ilustrativas. Não retratam as pessoas citadas no vídeo.'
QN={'linha_do_rap':'Linha do Rap','destino_rap':'Destino Rap','mito_ou_fato':'Mito ou Fato','caderno_do_rap':'Caderno do Rap','raiz':'Raiz','por_tras_da_faixa':'Por Trás da Faixa','voce_sabia':'Você Sabia?','quebrada_que_transforma':'Quebrada que Transforma','do_bronx_pro_mundo':'Do Bronx pro Mundo','mulheres_no_mic':'Mulheres no Mic'}
d=[r['resumo'],'',f"Quadro: {QN[r['quadro']]}",'','Capítulos:']+[f'{m} {n}' for m,n in ok]
d+=['','Fontes consultadas:']+['• '+f for f in r['fontes']]
d+=['','Roteiro pesquisado e escrito pela RapVoz, com checagem dos fatos em pelo menos três fontes. Narração com voz sintética e ilustrações próprias do canal.','',' '.join(r['hashtags']),'',AVISO]
desc='\n'.join(d)
assert len(desc)<=5000, len(desc)
post={'title':r['titulo_video'][:100],'description':desc,'tags':r['tags']}
json.dump(post,open(f'/home/claude/rv/out_yt/{v}/post.json','w'),ensure_ascii=False,indent=1)
print(post['title'],len(post['title']),'| desc',len(desc),'| capítulos',len(ok)); print(desc)
