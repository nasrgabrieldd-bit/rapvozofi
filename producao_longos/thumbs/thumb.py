#!/usr/bin/env python3
"""Thumb RapVoz 1280x720 com layouts variados.
Uso: python3 thumb.py spec.json
spec = {
  "arte": "arte.png", "espelhar": false,
  "layout": "dir" | "esq" | "centro",      # onde fica o rosto principal
  "rosto": [x0, y0, x1, y1],               # caixa do rosto na arte (0-1). Sem ela, tenta detectar.
  "chamada": "PERGUNTA CURTA?",            # pílula amarela (até ~5 palavras)
  "linhas": ["LINHA 1", "LINHA 2"],        # frase grande (2 linhas, 2-3 palavras cada)
  "destaque": 1,                           # linha em amarelo
  "polaroids": ["cena.jpg"],               # 0 a 2; entram inteiras, sem corte
  "seta": true,
  "saida": "thumb.jpg"
}
Regras: rosto inteiro na tela, nada por cima do rosto, texto dentro da tela.
"""
import json, sys, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

W, H = 1280, 720
ANTON = '/home/claude/longos2/base/assets/fonts/Anton-Regular.ttf'
ROSA, ROXO, AMAR, BRANCO, PRETO = (255, 64, 170), (196, 82, 255), (255, 212, 0), (255, 255, 255), (0, 0, 0)
M = 36  # margem de segurança
def F(s): return ImageFont.truetype(ANTON, s)

def detecta_rosto(im):
    try:
        import cv2, numpy as np
        g = cv2.cvtColor(np.array(im.convert('RGB')), cv2.COLOR_RGB2GRAY)
        c = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        fs = c.detectMultiScale(g, 1.1, 5, minSize=(im.width // 12, im.width // 12))
        if len(fs):
            x, y, w, h = max(fs, key=lambda f: f[2] * f[3])
            return [x / im.width, y / im.height, (x + w) / im.width, (y + h) / im.height]
    except Exception:
        pass
    return None

def posiciona(arte, rosto, layout):
    """Escala e desloca a arte para o rosto cair no lugar do layout, sem sobrar borda."""
    iw, ih = arte.size
    rx0, ry0, rx1, ry1 = rosto
    alvo_x = {'dir': 0.70, 'esq': 0.30, 'centro': 0.50}[layout] * W
    alvo_alt = (0.50 if layout != 'centro' else 0.40) * H       # altura do rosto+cabelo na tela
    s = max(W / iw, H / ih, alvo_alt / ((ry1 - ry0) * ih * 1.6))
    s = min(s, max(W / iw, H / ih) * 1.9)
    nw, nh = int(iw * s), int(ih * s)
    cx, cy = (rx0 + rx1) / 2 * nw, (ry0 + ry1) / 2 * nh
    alvo_y = (0.40 if layout != 'centro' else 0.33) * H
    ox = min(max(cx - alvo_x, 0), nw - W); oy = min(max(cy - alvo_y, 0), nh - H)
    img = arte.resize((nw, nh), Image.LANCZOS).crop((int(ox), int(oy), int(ox) + W, int(oy) + H))
    caixa = (rx0 * nw - ox, ry0 * nh - oy, rx1 * nw - ox, ry1 * nh - oy)
    # margem em volta do rosto (cabelo, queixo): nada de texto aqui
    bw, bh = caixa[2] - caixa[0], caixa[3] - caixa[1]
    livre = (caixa[0] - bw * 0.35, caixa[1] - bh * 0.5, caixa[2] + bw * 0.35, caixa[3] + bh * 0.45)
    return img, caixa, livre

def cruza(a, b):
    return not (a[2] <= b[0] or b[2] <= a[0] or a[3] <= b[1] or b[3] <= a[1])

def sombra_lado(img, layout):
    sh = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(sh)
    if layout == 'centro':
        for y in range(H // 2, H):
            t = (y - H // 2) / (H // 2); d.line([(0, y), (W, y)], fill=(8, 0, 18, int(215 * t ** 1.3)))
    else:
        for i in range(720):
            x = i if layout == 'dir' else W - 1 - i
            d.line([(x, 0), (x, H)], fill=(8, 0, 18, int(185 * (1 - i / 720) ** 1.2)))
    img.alpha_composite(sh)

def glow(img, cx, cy, r, cor, a=120):
    g = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=cor + (a,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(r // 2)))

def polaroid(img, src, x, y, larg, ang):
    """A imagem entra inteira, na proporção dela: nada cortado."""
    src = src.convert('RGB'); h = int(larg * src.height / src.width)
    p = Image.new('RGBA', (larg + 20, h + 20), BRANCO + (255,))
    p.paste(src.resize((larg, h), Image.LANCZOS), (10, 10))
    p = p.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 170), (x + 10, y + 14, x + 10 + p.width, y + 14 + p.height), p)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    img.alpha_composite(p, (x, y))
    return (x, y, x + p.width, y + p.height)

def selo(img, lado):
    d = ImageDraw.Draw(img); f = F(30); t = 'RAPVOZ · DOC'
    bb = d.textbbox((0, 0), t, font=f); w = bb[2] + 32
    x = M if lado == 'esq' else W - M - w
    d.rounded_rectangle((x, 26, x + w, 26 + bb[3] + 18), 12, fill=ROSA)
    d.text((x + 16, 30), t, font=f, fill=BRANCO)
    return (x, 26, x + w, 26 + bb[3] + 18)

def seta(img, p0, p1, cor=(255, 40, 40), larg=14):
    d = ImageDraw.Draw(img)
    d.line([p0, p1], fill=PRETO, width=larg + 10); d.line([p0, p1], fill=cor, width=larg)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); L = 40
    d.polygon([p1, (p1[0] - L * math.cos(a - .5), p1[1] - L * math.sin(a - .5)), (p1[0] - L * math.cos(a + .5), p1[1] - L * math.sin(a + .5))], fill=cor, outline=PRETO)

def bloco_texto(d, chamada, linhas, larg_max, tam_max=140):
    """Escolhe o maior tamanho que cabe na largura."""
    tam = tam_max
    while tam > 70:
        w = max(d.textbbox((0, 0), t, font=F(tam), stroke_width=9)[2] for t in linhas)
        if w <= larg_max: break
        tam -= 4
    tc = 46
    while tc > 28 and d.textbbox((0, 0), chamada, font=F(tc))[2] + 40 > larg_max: tc -= 2
    return tam, tc

def monta(spec):
    arte = Image.open(spec['arte']).convert('RGB')
    if spec.get('espelhar'): arte = arte.transpose(Image.FLIP_LEFT_RIGHT)
    layout = spec.get('layout', 'dir')
    rosto = spec.get('rosto') or detecta_rosto(arte)
    if not rosto: sys.exit('rosto não encontrado: passe "rosto" no spec')
    if spec.get('espelhar') and spec.get('rosto'):
        rosto = [1 - rosto[2], rosto[1], 1 - rosto[0], rosto[3]]
    img, caixa, livre = posiciona(arte, rosto, layout)
    img = ImageEnhance.Contrast(ImageEnhance.Color(img).enhance(1.15)).enhance(1.06).convert('RGBA')
    sombra_lado(img, layout)
    cxr = (caixa[0] + caixa[2]) / 2
    glow(img, int(cxr + (120 if layout == 'dir' else -120)), int(caixa[1]), 260, ROSA if layout != 'esq' else ROXO, 70)
    d = ImageDraw.Draw(img)
    linhas, chamada, dest = spec['linhas'], spec['chamada'], spec.get('destaque', 1)
    # área do texto
    if layout == 'dir':   area = (M, M, int(min(livre[0] - 20, 640)), H - M); alinha = 'left'
    elif layout == 'esq': area = (int(max(livre[2] + 20, 640)), M, W - M, H - M); alinha = 'right'
    else:                 area = (M, M, W - M, H - M); alinha = 'center'
    x0, _, x1, y1 = area; larg = x1 - x0
    tam, tc = bloco_texto(d, chamada, linhas, larg)
    bbc = d.textbbox((0, 0), chamada, font=F(tc)); pw, ph = bbc[2] + 40, bbc[3] + 24
    while True:
        alt_lin = int(tam * 1.0)
        y_lin = y1 - 2 * alt_lin - 6
        y_pil = y_lin - ph - 14
        bloco = (x0, y_pil, x1, y1)
        if layout != 'centro' or not cruza(bloco, livre) or tam <= 80: break
        tam -= 6; tc = max(40, tc - 1); bbc = d.textbbox((0, 0), chamada, font=F(tc)); pw, ph = bbc[2] + 40, bbc[3] + 24
    def xal(w): return x0 if alinha == 'left' else (x1 - w if alinha == 'right' else x0 + (larg - w) // 2)
    # pílula
    xp = xal(pw)
    d.rounded_rectangle((xp, y_pil, xp + pw, y_pil + ph), 14, fill=AMAR, outline=PRETO, width=5)
    d.text((xp + 20, y_pil + 6), chamada, font=F(tc), fill=PRETO)
    caixas_txt = [(xp, y_pil, xp + pw, y_pil + ph)]
    # linhas
    for i, t in enumerate(linhas):
        f = F(tam); bb = d.textbbox((0, 0), t, font=f, stroke_width=9); w = bb[2]
        x = xal(w); y = y_lin + i * alt_lin - bb[1] + 4
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x + 7, y + 9), t, font=f, fill=(0, 0, 0, 210), stroke_width=11, stroke_fill=(0, 0, 0, 210))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(img)
        d.text((x, y), t, font=f, fill=AMAR if i == dest else BRANCO, stroke_width=9, stroke_fill=PRETO)
        caixas_txt.append((x, y + bb[1], x + w, y + bb[3]))
    # selo do lado do texto
    sc = selo(img, 'esq' if layout in ('dir', 'centro') else 'dir')
    # polaroids na faixa de cima do lado do texto, sem tocar rosto nem texto
    pols = spec.get('polaroids', [])[:2]
    alvo_seta = None
    for i, p in enumerate(pols):
        src = Image.open(p)
        lp = 250 if len(pols) == 1 else 210
        if layout == 'dir':   px = M + 8 + i * (lp + 14)
        elif layout == 'esq': px = W - M - (lp + 40) - i * (lp + 14)
        else:                 px = (M + 10) if i == 0 else W - M - lp - 40
        py = sc[3] + 18 + (i * 16 if layout != 'centro' else 0)
        cx = polaroid(img, src, px, py, lp, (-6 if i == 0 else 6) * (1 if layout != 'esq' else -1))
        for c in caixas_txt + [tuple(livre)]:
            if cruza(cx, c): print('AVISO: polaroid encosta em', c)
        if i == 0: alvo_seta = cx
    if spec.get('seta', True) and alvo_seta and layout != 'centro':
        pil = caixas_txt[0]
        if layout == 'dir': seta(img, (pil[0] + pw * 0.75, pil[1] - 6), (alvo_seta[2] - 50, alvo_seta[3] - 14))
        else:               seta(img, (pil[2] - pw * 0.75, pil[1] - 6), (alvo_seta[0] + 50, alvo_seta[3] - 14))
    for c in caixas_txt:
        if cruza(c, tuple(caixa)): print('AVISO: texto sobre o rosto', c)
        if c[0] < 0 or c[2] > W or c[1] < 0 or c[3] > H: print('AVISO: texto fora da tela', c)
    img.convert('RGB').save(spec['saida'], quality=92)
    print('ok', spec['saida'], 'rosto', [int(v) for v in caixa])

if __name__ == '__main__':
    monta(json.load(open(sys.argv[1], encoding='utf-8')))
