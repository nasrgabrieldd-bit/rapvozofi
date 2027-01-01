import json, re, sys, unicodedata
sys.path.insert(0, '/tmp/ta_scripts')
from dados import I
R = '/home/claude/rapvozofi/'
pub = json.load(open(R + 'youtube/publicacao.json'))['itens']
vid = {x['id']: x.get('video_id') for x in pub}
ordem = [x['id'] for x in sorted(pub, key=lambda x: x.get('fica_publico') or '') if not x['id'].startswith('sc_')]
mini = json.load(open(R + 'youtube/miniaturas_v2.json'))
antigas = {k: (v[1] + ' / ' + v[2], v[3]) for k, v in mini.items()}
antigas.update({'yt_040': ('40 ANOS DE RAP / NO GTA', ''), 'yt_041': ('O RAP DE NOVA YORK / NO GTA', ''),
                'yt_042': ('AS RÁDIOS DE RAP DO / GTA V', ''), 'yt_008': ('', ''),
                'esp_01': ('A LINHA DO RAP NACIONAL', '1980 A 2026'), 'esp_02': ('AS FERRAMENTAS DO RAP:', 'MITO OU FATO?'),
                'esp_03': ('A LINHA DO TRAP BR', 'ATLANTA A LISBOA'), 'esp_04': ('O RAP DO NORDESTE', 'ATÉ O GRAMMY'),
                'esp_05': ('GRAFITE NO BRASIL:', 'MITO OU FATO?'), 'esp_06': ('A LINHA DO RAP CARIOCA', '1993 A 2026'),
                'esp_07': ('O RAP EM 2026', 'O QUE ROLOU'), 'rauls_longo': ('DE ONDE VEM "RAULS"?', 'A GÍRIA QUE VIROU SÉRIE')})
tit = {}
for i in range(1, 43):
    p = R + (f'roteiros/longos/yt_{i:03d}.json' if i < 40 else f'lote6/roteiros/yt_{i:03d}.json')
    tit[f'yt_{i:03d}'] = json.load(open(p))['titulo_video']
tit['esp_01'] = json.load(open(R + 'roteiros/especiais/esp_01/roteiro.json'))['titulo_video']
for i in range(2, 7):
    tit[f'esp_0{i}'] = json.load(open(R + f'especiais/esp_0{i}/roteiro.json'))['titulo_video']
tit['esp_07'] = 'O rap em 2026: o tributo aos Racionais no Grammy Latino, a batalha no viaduto e o streaming'
tit['rauls_longo'] = 'Rauls (Netflix): Samuel Naor, o Biel, as gírias, o funk e os golpes fora da tela (título exato não está nos arquivos; S&C 31552)'

def norm(w):
    w = unicodedata.normalize('NFD', w.lower()); return ''.join(c for c in w if unicodedata.category(c) != 'Mn')
STOP = set('a o e de do da dos das no na nos nas em um uma pra pro por que se ao à as os é ele ela rap hip hop hip-hop 1º 1ª só mais sem com ate até qual quem'.split())
def palavras(t): return {norm(w) for w in re.findall(r"[\wÀ-ÿ'$.-]+", t) if norm(w) not in STOP and len(w) > 1}

byid = {x['id']: x for x in I}
assert set(byid) == set(ordem), (set(byid) ^ set(ordem))
prob = []
for n, i in enumerate(ordem):
    x = byid[i]
    novo = palavras(x['chamada'] + ' ' + ' '.join(x['linhas']))
    velho = palavras(tit[i] + ' ' + ' '.join(antigas.get(i, ('', ''))))
    rep = novo & velho
    if rep: prob.append(f'{i}: repete {sorted(rep)}')
    if len(x['chamada']) > 20: prob.append(f'{i}: chamada longa {len(x["chamada"])}')
    for l in x['linhas']:
        if not 1 <= len(l.split()) <= 3: prob.append(f'{i}: linha com {len(l.split())} palavras: {l}')
    if n:
        a = byid[ordem[n - 1]]
        if a['layout'] == x['layout']: prob.append(f'layout igual {a["id"]} {i}')
        if a['gatilho'] == x['gatilho']: prob.append(f'gatilho igual {a["id"]} {i}')
print('\n'.join(prob) or 'OK')

out = []
for n, i in enumerate(ordem):
    x = byid[i]
    out.append(dict(id=i, ordem_publicacao=n + 1, video_id=vid[i], tema=tit[i],
                    thumb_antiga=' '.join(p for p in antigas.get(i, ('', '')) if p) or None,
                    pessoa_principal=x['pessoa'], layout=x['layout'], chamada=x['chamada'], linhas=x['linhas'],
                    destaque=x['destaque'], gatilho=x['gatilho'], fato_que_sustenta=x['fato'],
                    arte=f'{i}_TA.png'))
json.dump(out, open(R + 'producao_longos/thumbs/antigos/frases.json', 'w'), ensure_ascii=False, indent=1)

# ---------- pedidos ao Codex ----------
LAY = {'dir': ('DIREITA', 'rosto centralizado na metade direita (centro do rosto ~70% da largura, ~38% da altura); a METADE ESQUERDA fica escura e calma para o texto'),
       'esq': ('ESQUERDA', 'rosto centralizado na metade esquerda (centro do rosto ~30% da largura, ~38% da altura); a METADE DIREITA fica escura e calma para o texto'),
       'centro': ('CENTRO', 'rosto(s) no meio (centro ~50% da largura, ~30% da altura), um pouco menor(es); o TERÇO DE BAIXO fica escuro e calmo para o texto')}
LAYOBJ = {'dir': 'o objeto/cena principal fica na metade direita; a METADE ESQUERDA fica escura e calma para o texto',
          'esq': 'o objeto/cena principal fica na metade esquerda; a METADE DIREITA fica escura e calma para o texto',
          'centro': 'o objeto/cena principal fica no meio, um pouco acima do centro; o TERÇO DE BAIXO fica escuro e calmo para o texto'}

def cab(k, ids):
    return f"""PEDIDO PARA O CODEX — ARTE DAS THUMBS NOVAS DOS LONGOS ANTIGOS (RapVoz) — PARTE {k} DE 3 — padrão visual RapVoz com layouts variados

Salvar em: C:\\Users\\User\\Downloads\\RAPVOZ\\rapvoz_thumbs\\antigos\\   (nomes: exatamente o código do item + .png, ex.: {ids[0]}_TA.png)
Entregar em zip: rapvoz_thumbs_antigos_parte{k}.zip
Itens desta parte: {len(ids)} ({ids[0]}_TA a {ids[-1]}_TA)

O QUE É
São as capas novas dos vídeos longos que já estão no canal (a arte antiga se perdeu). Arte no padrão visual do canal: rosto grande, fundo escuro com rosa e roxo. A POSIÇÃO DO ROSTO MUDA EM CADA THUMB: siga o "LAYOUT" de cada item. Você faz SÓ A ARTE, SEM NENHUM TEXTO. A frase grande, a chamada amarela, o selo RAPVOZ, as polaroids e a seta eu coloco depois por cima.

REFERÊNCIA DE CADA PESSOA
- Busque você mesmo fotos públicas de referência da pessoa, da época pedida (buscas em "Como achar referência:" de cada item). Prefira divulgação, agência, imprensa ou Wikimedia Commons. A foto serve só para a semelhança do rosto: não copie pose, roupa com marca nem fundo. Não coloque as fotos no zip.
- Se não achar foto confiável, desenhe uma figura coerente com a descrição e anote o código num LEIA.txt dentro do zip (eu aviso o Gabriel para conferir a semelhança).
- Itens marcados "SEM PESSOA": não desenhe pessoa real; é um objeto ou uma cena forte em ilustração, no mesmo padrão de cor e luz.

REGRAS PARA TODAS
- Formato 1280x720 (16:9), PNG.
- Pessoa real: ILUSTRAÇÃO digital pintada (traço visível), NUNCA foto realista. Rosto reconhecível, grande, com expressão FORTE e respeitosa. Nada de caricatura, deboche ou estereótipo; pele, cabelo e corpo fiéis à referência.
- ENQUADRAMENTO DO ROSTO (muito importante): a cabeça inteira dentro da imagem, do peito para cima, com FOLGA de ~8% da altura entre o topo do cabelo (ou chapéu/boné) e a borda de cima. Sem cortar cabelo, testa, queixo ou orelhas. Nada na frente do rosto (microfone, mão ou objeto ficam abaixo do queixo ou ao lado).
- Duas pessoas no mesmo item: os dois rostos inteiros, do mesmo tamanho, lado a lado, sem um cobrir o outro.
- LAYOUT (vem em cada item):
  · DIREITA: rosto centralizado na metade direita (centro do rosto ~70% da largura, ~38% da altura). A metade esquerda fica escura e calma (entra o texto).
  · ESQUERDA: rosto centralizado na metade esquerda (centro do rosto ~30% da largura, ~38% da altura). A metade direita fica escura e calma (entra o texto).
  · CENTRO: rosto no meio (centro do rosto ~50% da largura, ~30% da altura), um pouco menor. O terço de baixo fica escuro e calmo (entra o texto, centralizado).
- Cores bem saturadas e contraste alto: fundo escuro com brilho forte rosa (#FF40AA) e roxo (#C452FF) atrás da pessoa, luz de palco, contorno de luz no cabelo e nos ombros. Cada item diz se entra um toque da cor do quadro (só um detalhe: uma luz, um reflexo, um objeto).
- O CANTO DE BAIXO À DIREITA fica sem nada importante (ali o YouTube mostra a duração).
- Menores de 18 anos: só de costas ou em silhueta, nunca o rosto.
- PROIBIDO: qualquer texto, letra ou número (inclusive em placas, telas, botões, cartazes e roupas); logos, marcas e escudos (inclusive em roupas, bonés, tênis — nada de listras de marca — e palco); capas de disco reais; troféus e medalhas reais (Grammy, Oscar, Emmy, leão de Cannes, medalha olímpica etc.: se precisar, só um brilho dourado abstrato); obras de arte reais (grafites e murais de artistas, pinturas); personagens de filme, série ou jogo e telas de jogo; armas, polícia, prisão, crime ou violência.

LISTA DE IMAGENS ({len(ids)})
"""

def item(x):
    i = x['id']; L = LAY[x['layout']]
    quem = x['quem']
    expr = f" Expressão: {x['expressao']}." if x['expressao'] != '—' else ''
    if 'DE COSTAS' in quem:
        enq = "Enquadre: cabeça e ombros DE COSTAS na metade esquerda (centro da cabeça ~30% da largura, ~40% da altura), cabeça inteira com ~8% de folga acima do cabelo; a METADE DIREITA fica escura e calma para o texto; canto de baixo à direita livre. A referência serve só para cabelo, porte e roupa."
        expr = f" Postura: {x['expressao']}."
    elif x['pessoa']:
        enq = f"Enquadre: {L[1]}; cabeça inteira com ~8% de folga acima do cabelo; canto de baixo à direita livre."
    else:
        enq = f"Enquadre: {LAYOBJ[x['layout']]}; canto de baixo à direita livre."
    toque = f" Fundo escuro com brilho rosa #FF40AA e roxo #C452FF" + (f", com um toque do {x['toque']}." if x['toque'] else ".")
    busc = '; '.join(f'"{b}"' for b in x['buscas'])
    txt = f"{x['chamada']}\" + \"{x['linhas'][0]} / {x['linhas'][1]}\" ({x['linhas'][x['destaque']]} em amarelo)"
    return (f"- **{i}_TA** — LAYOUT: {L[0]}. {quem}.{expr} Cena: {x['cena']}. {enq}{toque} SEM TEXTO.\n"
            f"  Como achar referência: {busc}.\n"
            f"  Texto que vou pôr: chamada \"{txt}.\n")

yt = lambda x: x['id'].startswith('yt_')
partes = [[x for x in I if yt(x) and x['id'] <= 'yt_017'], [x for x in I if yt(x) and 'yt_018' <= x['id'] <= 'yt_034'],
          [x for x in I if not yt(x) or x['id'] >= 'yt_035']]
ord3 = [f'yt_{n:03d}' for n in range(35, 43)] + [f'esp_0{n}' for n in range(1, 8)] + ['rauls_longo']
partes[2].sort(key=lambda x: ord3.index(x['id']))
for k, p in enumerate(partes, 1):
    ids = [x['id'] for x in p]
    s = cab(k, ids) + '\n' + '\n'.join(item(x) for x in p)
    s += "\nNo fim, confira cada PNG: 1280x720, rosto inteiro com folga em cima, lado do texto escuro e vazio, canto de baixo à direita livre, nenhuma letra, número ou logo em lugar nenhum.\n"
    open(f'/mnt/user-data/outputs/codex/pedido_codex_thumbs_antigos_parte{k}.txt', 'w').write(s)
    print(k, len(ids), ids[0], ids[-1])
