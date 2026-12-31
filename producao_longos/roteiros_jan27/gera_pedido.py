#!/usr/bin/env python3
"""Gera os pedidos do Codex (personagens + cenas) a partir do roteiro Markdown.
Uso: python3 gera_pedido.py L6 L6_v1.md
Saída: pedidos/pedido_codex_<L>_personagens.txt e pedidos/pedido_codex_<L>_cenas.txt
"""
import re, sys, os

L, md = sys.argv[1], sys.argv[2]
txt = open(md, encoding='utf-8').read()
titulo = txt.splitlines()[0].lstrip('# ').strip()

def secao(nome):
    m = re.search(r'^## ' + re.escape(nome) + r'.*?$(.*?)(?=^## |\Z)', txt, re.S | re.M)
    return m.group(1).strip() if m else ''

def itens(corpo):
    # mantém só os itens da lista (do primeiro "- **" em diante)
    m = re.search(r'^- (\*\*)?' + L + r'_', corpo, re.M)
    return corpo[m.start():].strip() if m else corpo

pers = itens(secao('Personagens'))
cen = itens(secao('Pedido de imagens'))
npers = len(re.findall(r'^- (?:\*\*)?' + L + r'_P\d+', pers, re.M))
ncen = len(re.findall(r'^- (?:\*\*)?' + L + r'_\d+', cen, re.M))
pasta = rf'C:\Users\User\Downloads\RAPVOZ\rapvoz_longos\{L}'

COMUM = """- Formato HORIZONTAL 1920x1080 (16:9).
- PROIBIDO: texto, letras ou números na imagem; logos, marcas e escudos (inclusive em roupas, bonés, tênis, instrumentos, palco, ônibus e metrô); capas de disco reais; letras de música; troféus reais (use troféu de forma abstrata); obras de arte reais; armas, polícia, prisão, crime ou violência; crianças com rosto visível (criança só de costas ou sem rosto).
- Deixe uma faixa calma no terço de baixo (entra a legenda) e o lado indicado em cada item calmo e escuro (entra o texto do vídeo)."""

p1 = f"""PEDIDO PARA O CODEX — PERSONAGENS DO VÍDEO LONGO {L} (RapVoz) — {titulo}

Salvar em: {pasta}\\   (nomes: exatamente o código do item + .png, ex.: {L}_P1.png)
Entregar em zip: rapvoz_{L}_personagens.zip

ANTES DE DESENHAR: REFERÊNCIA DE CADA PESSOA
- Para cada item, busque você mesmo fotos públicas de referência da pessoa, usando as buscas de "Como achar referência" (nome + época/evento). Prefira fotos de divulgação, de agência, de imprensa ou do Wikimedia Commons, da época pedida (idade, cabelo, barba, porte).
- A foto serve só para a semelhança do rosto. Não copie pose, enquadramento, roupa com marca nem fundo da foto. Não coloque as fotos no zip.
- Se não achar foto confiável de alguém, desenhe uma figura coerente com a descrição, sem inventar traço marcante, e anote o código do item num arquivo LEIA.txt dentro do zip.

REGRAS PARA TODAS AS IMAGENS DESTE LOTE
- Estilo: ilustração digital pintada (pintura digital marcante), tons quentes com sombras profundas, luz de palco, de fim de tarde ou de luminária. Mesma luz e acabamento em todas, para o vídeo não mudar de cara.
- Pessoa real: ILUSTRAÇÃO, nunca foto realista. Rosto reconhecível pela referência, de frente ou em três quartos, expressão respeitosa. Nada de caricatura, deboche, exagero de traço ou estereótipo; pele, cabelo e corpo fiéis à referência.
{COMUM}

LISTA DE IMAGENS ({npers})
{pers}
"""

p2 = f"""PEDIDO PARA O CODEX — IMAGENS DE CENA DO VÍDEO LONGO {L} (RapVoz) — {titulo}

Salvar em: {pasta}\\   (nomes: exatamente o código do item + .png, ex.: {L}_1.png)
Entregar em zip: rapvoz_{L}_cenas.zip

REGRAS PARA TODAS AS IMAGENS
- Lugares, objetos e multidões genéricas (de costas): FOTORREALISTA (foto de câmera, cor natural noturna ou de fim de tarde, sem tingir de roxo). Época certa quando o item pedir.
- Quando um item indicar "Buscar:", procure você mesmo fotos do lugar real para acertar a arquitetura e a época; não copie a foto.
- Sem pessoas em destaque e sem rostos reconhecíveis.
{COMUM}

LISTA DE IMAGENS ({ncen})
{cen}
"""

os.makedirs('pedidos', exist_ok=True)
for nome, corpo in ((f'pedidos/pedido_codex_{L}_personagens.txt', p1), (f'pedidos/pedido_codex_{L}_cenas.txt', p2)):
    open(nome, 'w', encoding='utf-8').write(corpo)
    print(nome, len(corpo))
print('personagens', npers, 'cenas', ncen)
