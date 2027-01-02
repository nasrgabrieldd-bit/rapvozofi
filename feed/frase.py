"""Gera o post de frase do RapVoz (fundo preto, frase centralizada, logo embaixo).

Uso: python3 frase.py "texto da frase" saida.png [--credito "LINHA 1|LINHA 2"]
Tamanho 1080x1350 (4:5, o máximo que a API do Instagram aceita em altura).
"""
import argparse, os
from PIL import Image, ImageDraw, ImageFont

AQUI = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350
FONTE = os.path.join(AQUI, 'fonts', 'Lato-Regular.ttf')
FONTE_CRED = os.path.join(AQUI, 'fonts', 'Lato-Bold.ttf')
LOGO = os.path.join(AQUI, 'logo_rapvoz.png')
LARG_MAX = 720


def largura(txt, fonte, esp):
    if not txt:
        return 0
    return sum(fonte.getlength(c) for c in txt) + esp * (len(txt) - 1)


def desenha_espacado(d, x, y, txt, fonte, esp, cor):
    for c in txt:
        d.text((x, y), c, font=fonte, fill=cor)
        x += fonte.getlength(c) + esp


def quebra(texto, fonte, esp, larg_max):
    linhas, atual = [], ''
    for p in texto.split():
        teste = (atual + ' ' + p).strip()
        if largura(teste, fonte, esp) <= larg_max or not atual:
            atual = teste
        else:
            linhas.append(atual)
            atual = p
    if atual:
        linhas.append(atual)
    # evita viúva: última linha com uma palavra só puxa uma da anterior
    if len(linhas) > 1 and len(linhas[-1].split()) == 1 and len(linhas[-2].split()) > 2:
        a = linhas[-2].split()
        linhas[-2], linhas[-1] = ' '.join(a[:-1]), a[-1] + ' ' + linhas[-1]
    return linhas


def gera(texto, saida, credito=None):
    texto = '\u201c' + texto.strip().strip('"\u201c\u201d').upper() + '\u201d'
    tam = 74
    while True:
        f = ImageFont.truetype(FONTE, tam)
        esp = tam * 0.085
        linhas = quebra(texto, f, esp, LARG_MAX)
        if len(linhas) <= 6 or tam <= 52:
            break
        tam -= 4
    passo = int(tam * 1.17)
    asc, desc = f.getmetrics()

    fc = ImageFont.truetype(FONTE_CRED, 24)
    esp_c = 24 * 0.2
    cred = [c.strip().upper() for c in credito.split('|')] if credito else []

    logo = Image.open(LOGO)
    alt_txt = passo * (len(linhas) - 1) + asc
    alt_cred = (len(cred) * 37) if cred else 0
    gap1 = 88 if cred else 110
    gap2 = 90
    total = alt_txt + (gap1 + alt_cred - 37 + 24 + gap2 if cred else gap1) + logo.height
    y0 = (H - total) // 2 + 10

    im = Image.new('RGB', (W, H), (0, 0, 0))
    d = ImageDraw.Draw(im)
    y = y0
    for ln in linhas:
        desenha_espacado(d, (W - largura(ln, f, esp)) / 2, y, ln, f, esp, (255, 255, 255))
        y += passo
    y = y0 + alt_txt + gap1
    for c in cred:
        desenha_espacado(d, (W - largura(c, fc, esp_c)) / 2, y, c, fc, esp_c, (255, 255, 255))
        y += 37
    if cred:
        y = y - 37 + 24 + gap2
    im.paste(logo, ((W - logo.width) // 2, int(y)), logo)
    im.save(saida, quality=95)
    return linhas


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('texto')
    ap.add_argument('saida')
    ap.add_argument('--credito')
    a = ap.parse_args()
    print(gera(a.texto, a.saida, a.credito))
