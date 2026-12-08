import json,sys
Q={'raiz':('Raiz','raiz'),'por_tras_da_faixa':('Por Trás da Faixa','por_tras_da_faixa'),'do_bronx_pro_mundo':('Do Bronx pro Mundo','do_bronx_pro_mundo'),
 'quebrada_que_transforma':('Quebrada que Transforma','quebrada_que_transforma'),'mulheres_no_mic':('Mulheres no Mic','mulheres_no_mic'),'voce_sabia':('Você Sabia?','voce_sabia')}
pl=json.load(open('/home/claude/rv/yt/playlists.json'))
v=sys.argv[1]; r=json.load(open(f'/home/claude/rv/roteiros/{v}.json'))
tema=Q.get(r['quadro'],(r['quadro'],))[0]
post=r['post']; parts=post.split('\n\n')
desc='\n\n'.join(p+' #shorts' if p.startswith('#') else p for p in parts)
tags=[h.strip('#') for p in parts if p.startswith('#') for h in p.split()]
title=f"{r['gancho']} | {tema}"
print(json.dumps({'content':post,'title':title,'len':len(title),'playlist':pl[r['quadro']],'desc':desc,'tags':tags},ensure_ascii=False,indent=1))
