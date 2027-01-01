#!/usr/bin/env python3
import json, sys, os
d = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'catalogo.json'), encoding='utf-8'))
t = ' '.join(sys.argv[1:]).lower()
for i in d['itens']:
    if t in (i['busca_pexels'] + ' ' + i['categoria']).lower():
        print(f"{i['arquivo']}  ({i['duracao_s']} s){'  CUIDADO: ' + i['cuidado'] if i['cuidado'] else ''}")
