"""Põe as ilustrações de personagens (LN_Pk) nas cenas indicadas pela auditoria e ajusta o lado do texto.
uso: python3 aplica_personagens.py LN"""
import json, sys
L = sys.argv[1]; H = '/home/claude/longos2'
S = json.load(open(f'{H}/{L}/spec.json')); P = json.load(open(f'{H}/pedidos/personagens_{L}.json'))
idx = {(c['c'], c['p']): c for c in S['cenas']}; n = 0
for it in P:
    lado = 'L' if it.get('lado_texto', 'esquerda').startswith('esq') else 'R'
    for c, p in it['cenas']:
        sc = idx.get((c, p))
        if not sc: print('cena inexistente', it['id'], c, p); continue
        sc['bg'] = 'img:' + it['id']; sc.pop('dark', None); n += 1
        for e in sc.get('els', []):
            if e['k'] in ('big', 'card', 'tag', 'mono', 'pills', 'num', 'notif', 'stamp'):
                e['x'] = lado
for i in range(2, len(S['cenas'])):
    a, b, c = (S['cenas'][j]['bg'] for j in (i - 2, i - 1, i))
    if a == b == c: print('3 iguais seguidos em', i, a)
dados = sum(1 for c in S['cenas'] if c['bg'] == 'dados')
json.dump(S, open(f'{H}/{L}/spec.json', 'w'), ensure_ascii=False, indent=1)
print(L, n, 'cenas com personagem;', dados, 'de', len(S['cenas']), 'ainda em dados')
