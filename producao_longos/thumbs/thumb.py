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
    alvo_alt = (0.50 if layout != 'centro' else 0.34) * H       # altura do rosto+cabelo na tela
    s = max(W / iw, H / ih, alvo_alt / ((ry1 - ry0) * ih * 1.6))
    s = min(s, max(W / iw, H / ih) * 1.9)
    nw, nh = int(iw * s), int(ih * s)
    cx, cy = (rx0 + rx1) / 2 * nw, (ry0 + ry1) / 2 * nh
    alvo_y = (0.40 if layout != 'centro' else 0.27) * H
    ox = min(max(cx - alvo_x, 0), nw - W); oy = min(max(cy - alvo_y, 0), nh - H)
    topo_cabeca = ry0 * nh - (ry1 - ry0) * nh * 0.22
    if topo_cabeca - oy < 22: oy = max(0, topo_cabeca - 22)
    img = arte.resize((nw, nh), Image.LANCZOS).crop((int(ox), int(oy), int(ox) + W, int(oy) + H))
    caixa = (rx0 * nw - ox, ry0 * nh - oy, rx1 * nw - ox, ry1 * nh - oy)
    # margem em volta do rosto (cabelo, queixo): nada de texto aqui
    bw, bh = caixa[2] - caixa[0], caixa[3] - caixa[1]
    livre = (caixa[0] - bw * 0.12, caixa[1] - bh * 0.3, caixa[2] + bw * 0.12, caixa[3] + bh * 0.12)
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

def circulo(img, src, cx, cy, diam, foco, cor=AMAR):
    """Lupa redonda: mostra um detalhe da cena (foco = [x, y, raio] de 0 a 1, raio em fração da largura)."""
    src = src.convert('RGB'); fx, fy, fr = foco
    r = int(fr * src.width); x0, y0 = int(fx * src.width) - r, int(fy * src.height) - r
    x0 = max(0, min(x0, src.width - 2 * r)); y0 = max(0, min(y0, src.height - 2 * r))
    rec = src.crop((x0, y0, x0 + 2 * r, y0 + 2 * r)).resize((diam, diam), Image.LANCZOS)
    m = Image.new('L', (diam, diam), 0); ImageDraw.Draw(m).ellipse((0, 0, diam - 1, diam - 1), fill=255)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).ellipse((cx - diam // 2 + 8, cy - diam // 2 + 12, cx + diam // 2 + 8, cy + diam // 2 + 12), fill=(0, 0, 0, 170))
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(img)
    d.ellipse((cx - diam // 2 - 14, cy - diam // 2 - 14, cx + diam // 2 + 14, cy + diam // 2 + 14), fill=PRETO)
    d.ellipse((cx - diam // 2 - 10, cy - diam // 2 - 10, cx + diam // 2 + 10, cy + diam // 2 + 10), fill=cor)
    img.paste(rec, (cx - diam // 2, cy - diam // 2), m)
    return (cx - diam // 2 - 14, cy - diam // 2 - 14, cx + diam // 2 + 14, cy + diam // 2 + 14)

def seta_curva(img, p0, p1, curva=0.35, cor=(235, 30, 40)):
    """Seta grossa e curva, vermelha com borda branca e preta (estilo das refs)."""
    (x0, y0), (x1, y1) = p0, p1
    mx, my = (x0 + x1) / 2, (y0 + y1) / 2
    nx, ny = -(y1 - y0), (x1 - x0)
    cx, cy = mx + nx * curva, my + ny * curva
    pts = [((1 - t) ** 2 * x0 + 2 * (1 - t) * t * cx + t ** 2 * x1, (1 - t) ** 2 * y0 + 2 * (1 - t) * t * cy + t ** 2 * y1) for t in [i / 40 for i in range(41)]]
    corpo = pts[:-6]
    a = math.atan2(pts[-1][1] - pts[-7][1], pts[-1][0] - pts[-7][0]); L, A = min(60, 0.45 * math.dist(p0, p1)), 0.62
    ponta = [pts[-1], (pts[-1][0] - L * math.cos(a - A), pts[-1][1] - L * math.sin(a - A)), (pts[-1][0] - L * math.cos(a + A), pts[-1][1] - L * math.sin(a + A))]
    d = ImageDraw.Draw(img)
    for larg, c in ((38, PRETO), (30, BRANCO), (20, cor)):
        d.line(corpo, fill=c, width=larg, joint='curve')
        r = larg // 2; d.ellipse((corpo[0][0] - r, corpo[0][1] - r, corpo[0][0] + r, corpo[0][1] + r), fill=c)
    d.polygon(ponta, fill=PRETO)
    cxp = sum(p[0] for p in ponta) / 3; cyp = sum(p[1] for p in ponta) / 3
    enc = lambda k: [(cxp + (p[0] - cxp) * k, cyp + (p[1] - cyp) * k) for p in ponta]
    d.polygon(enc(0.86), fill=BRANCO); d.polygon(enc(0.70), fill=cor)

def balao(img, txt, x, y, cor_txt=PRETO, destaque=None, rabo='baixo-dir', tam=44):
    """Balão branco com rabicho, duas linhas (segunda pode ser vermelha)."""
    d = ImageDraw.Draw(img); linhas = txt.split('/')
    f = F(tam); ws = [d.textbbox((0, 0), t.strip(), font=f)[2] for t in linhas]
    w = max(ws) + 44; h = len(linhas) * int(tam * 1.08) + 26
    d.rounded_rectangle((x - 4, y - 4, x + w + 4, y + h + 4), 18, fill=PRETO)
    d.rounded_rectangle((x, y, x + w, y + h), 16, fill=BRANCO)
    tx = x + w - 70 if 'dir' in rabo else x + 40
    d.polygon([(tx, y + h - 2), (tx + 34, y + h - 2), (tx + 44, y + h + 30)], fill=BRANCO, outline=PRETO)
    for i, t in enumerate(linhas):
        t = t.strip(); cor = (230, 30, 40) if (destaque is not None and i == destaque) else cor_txt
        d.text((x + (w - ws[i]) // 2, y + 10 + i * int(tam * 1.08)), t, font=f, fill=cor)
    return (x, y, x + w, y + h + 30)

def selo(img, lado):
    d = ImageDraw.Draw(img); f = F(30); t = 'RAPVOZ · DOC'
    bb = d.textbbox((0, 0), t, font=f); w = bb[2] + 32
    x = M if lado == 'esq' else W - M - w
    d.rounded_rectangle((x, 36, x + w, 36 + bb[3] + 18), 12, fill=ROSA)
    d.text((x + 16, 40), t, font=f, fill=BRANCO)
    return (x, 36, x + w, 36 + bb[3] + 18)

def seta(img, p0, p1, cor=(255, 40, 40), larg=14):
    d = ImageDraw.Draw(img)
    d.line([p0, p1], fill=PRETO, width=larg + 10); d.line([p0, p1], fill=cor, width=larg)
    a = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); L = 40
    d.polygon([p1, (p1[0] - L * math.cos(a - .5), p1[1] - L * math.sin(a - .5)), (p1[0] - L * math.cos(a + .5), p1[1] - L * math.sin(a + .5))], fill=cor, outline=PRETO)

def bloco_texto(d, chamada, linhas, larg_max, tam_max=190):
    """Escolhe o maior tamanho que cabe na largura."""
    tam = tam_max
    while tam > 70:
        w = max(d.textbbox((0, 0), t, font=F(tam), stroke_width=9)[2] for t in linhas)
        if w <= larg_max: break
        tam -= 4
    tc = 58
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
    if layout == 'dir':   area = (M, M, int(min(livre[0] - 10, 720)), H - M); alinha = 'left'
    elif layout == 'esq': area = (int(max(livre[2] + 10, 560)), M, W - M, H - M); alinha = 'right'
    else:                 area = (M, M, W - M, H - M); alinha = 'center'
    x0, _, x1, y1 = area; larg = x1 - x0
    if alinha in ('right', 'center'): y1 = min(y1, H - 118)   # canto de baixo à direita é do YouTube
    tam, tc = bloco_texto(d, chamada, linhas, larg, 150 if (spec.get('polaroids') or spec.get('apoio')) and layout != 'centro' else 190)
    bbc = d.textbbox((0, 0), chamada, font=F(tc)); pw, ph = bbc[2] + 40, bbc[3] + 24
    def alturas(tam):
        hs = []
        for t in linhas:
            bb = d.textbbox((0, 0), t, font=F(tam), stroke_width=9); hs.append((bb[1], bb[3]))
        gap = int(tam * 0.07)
        return hs, sum(h[1] - h[0] for h in hs) + gap * (len(linhas) - 1), gap
    pilula_no_topo = False
    if layout == 'centro':
        tc = 48; bbc = d.textbbox((0, 0), chamada, font=F(tc)); pw, ph = bbc[2] + 40, bbc[3] + 24
        pilula_no_topo = pw <= livre[0] - M - 10
    while True:
        hs, alt_tot, gap = alturas(tam)
        y_lin = y1 - alt_tot
        y_pil = (M + 84) if pilula_no_topo else (y_lin - ph - 16)
        topo = y_lin if pilula_no_topo else y_pil
        if not cruza((x0, topo, x1, y1), livre) or tam <= 80: break
        tam -= 4
    def xal(w): return x0 if alinha == 'left' else (x1 - w if alinha == 'right' else x0 + (larg - w) // 2)
    # pílula
    xp = M if pilula_no_topo else xal(pw)
    d.rounded_rectangle((xp, y_pil, xp + pw, y_pil + ph), 14, fill=AMAR, outline=PRETO, width=5)
    d.text((xp + 20, y_pil + 6), chamada, font=F(tc), fill=PRETO)
    caixas_txt = [(xp, y_pil, xp + pw, y_pil + ph)]
    # linhas, empilhadas de baixo para cima até a margem
    y = y_lin
    for i, t in enumerate(linhas):
        f = F(tam); bb = d.textbbox((0, 0), t, font=f, stroke_width=9); w = bb[2]
        x = xal(w); yy = y - hs[i][0]
        sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
        ImageDraw.Draw(sh).text((x + 7, yy + 9), t, font=f, fill=(0, 0, 0, 210), stroke_width=11, stroke_fill=(0, 0, 0, 210))
        img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(img)
        d.text((x, yy), t, font=f, fill=AMAR if i == dest else BRANCO, stroke_width=9, stroke_fill=PRETO)
        caixas_txt.append((x, y, x + w, y + hs[i][1] - hs[i][0]))
        y += hs[i][1] - hs[i][0] + gap
    # selo do lado do texto
    sc = selo(img, 'esq' if layout in ('dir', 'centro') else 'dir')
    # polaroids na faixa de cima do lado do texto, sem tocar rosto nem texto
    apoio = spec.get('apoio') or [{'tipo': 'polaroid', 'img': p} for p in spec.get('polaroids', [])]
    pols = apoio[:2]
    alvo_seta = None
    for i, p in enumerate(pols):
        src = Image.open(p['img'])
        if p.get('tipo') == 'circulo' and layout != 'centro':
            # lupa no alto do lado do texto, encostada no rosto, sem tocar selo nem pílula
            topo = M
            diam = min(300, int(y_pil - 40 - topo - 28))
            if layout == 'dir':
                x0c = max(int(livre[0]) - diam - 60, M)
                if x0c < sc[2] + 30: topo = sc[3] + 30; diam = min(diam, int(y_pil - 40 - topo - 28))
            else:
                x0c = min(int(livre[2]) + 30, W - M - diam - 28)
                if x0c + diam + 28 > sc[0] - 30: topo = sc[3] + 30; diam = min(diam, int(y_pil - 40 - topo - 28))
            if diam < 230: print('círculo fora: ficaria pequeno demais'); continue
            cx = circulo(img, src, x0c + diam // 2 + 14, topo + diam // 2 + 14, diam, p.get('foco', [0.5, 0.5, 0.25]), ROSA if p.get('cor') == 'rosa' else AMAR)
            if alvo_seta is None: alvo_seta = cx
            continue
        lp = 250 if len(pols) == 1 else 210
        espaco = (y_pil - 60) - (sc[3] + 18)
        lp = min(lp, int((espaco - 20) * src.width / src.height))
        topo_livre = False
        if layout != 'centro' and lp < 160:
            # sem espaço embaixo do selo: vai para o alto, encostada no rosto
            lp = min(300, int(((y_pil - 50) - M - 20) * src.width / src.height))
            topo_livre = True
        if layout == 'centro' or lp < 200: print('apoio fora: sem espaço'); continue
        if layout == 'dir':   px = M + 8 + i * (lp + 14)
        elif layout == 'esq': px = W - M - (lp + 40) - i * (lp + 14)
        else:                 px = (M + 10) if i == 0 else W - M - lp - 40
        py = sc[3] + 18 + (i * 16 if layout != 'centro' else 0)
        if topo_livre:
            py = M - 6
            px = int(livre[0] - lp - 44) if layout == 'dir' else int(livre[2] + 24)
            px = max(sc[2] + 16, px) if layout == 'dir' else min(px, sc[0] - lp - 40)
        if p.get('tipo') != 'circulo' and lp < 320: print('polaroid fora: pequena demais'); continue
        if p.get('tipo') == 'circulo':
            diam = min(300, int((y_pil - 34) - py - 28))
            if diam < 230: print('círculo fora: ficaria pequeno demais'); continue
            ccx = px + diam // 2 + 14; ccy = py + diam // 2 + 14
            cx = circulo(img, src, ccx, ccy, diam, p.get('foco', [0.5, 0.5, 0.25]), ROSA if p.get('cor') == 'rosa' else AMAR)
        else:
            cx = polaroid(img, src, px, py, lp, (-6 if i == 0 else 6) * (1 if layout != 'esq' else -1))
        for c in caixas_txt + [tuple(livre)]:
            if cruza(cx, c): print('AVISO: polaroid encosta em', c)
        if alvo_seta is None: alvo_seta = cx
    tipo_seta = spec.get('seta', 'curva')
    if tipo_seta is True: tipo_seta = 'curva'
    if tipo_seta and alvo_seta and layout != 'centro':
        pil = caixas_txt[0]
        # sai da ponta de cima da pílula (lado de dentro) e para a ~15 px do apoio
        ecx, ecy = (alvo_seta[0] + alvo_seta[2]) / 2, (alvo_seta[1] + alvo_seta[3]) / 2
        if layout == 'dir': p0 = (pil[2] - 30, pil[1] - 10)
        else:               p0 = (pil[0] + 30, pil[1] - 10)
        ang = math.atan2(p0[1] - ecy, p0[0] - ecx); rr = (alvo_seta[2] - alvo_seta[0]) / 2 + 15
        p1 = (ecx + rr * math.cos(ang), ecy + rr * math.sin(ang))
        if math.dist(p0, p1) > 220:
            k = 220 / math.dist(p0, p1); p0 = (p1[0] + (p0[0] - p1[0]) * k, p1[1] + (p0[1] - p1[1]) * k)
        if math.dist(p0, p1) < 110: print('seta curta demais: sem seta')
        elif tipo_seta == 'reta': seta(img, p0, p1)
        else: seta_curva(img, p0, p1, -0.35 if layout == 'dir' else 0.35)
    if spec.get('balao'):
        b = spec['balao']
        caixas_txt.append(balao(img, b['texto'], int(b['x'] * W), int(b['y'] * H), destaque=b.get('destaque'), rabo=b.get('rabo', 'baixo-dir')))
    for c in caixas_txt:
        if cruza(c, tuple(caixa)): print('AVISO: texto sobre o rosto', c)
        if c[0] < 0 or c[2] > W or c[1] < 0 or c[3] > H: print('AVISO: texto fora da tela', c)
    if spec.get('titulo'):
        import re
        pal = lambda t: {w for w in re.findall(r'[a-zà-ú0-9]{4,}', t.lower())}
        rep = pal(spec['titulo']) & pal(' '.join(linhas + [chamada]))
        if rep: print('AVISO: frase repete o título:', sorted(rep))
    for c in caixas_txt:
        if c[2] > 1080 and c[3] > 620: print('AVISO: texto no canto da duração', c)
    img.convert('RGB').save(spec['saida'], quality=92)
    print('ok', spec['saida'], 'rosto', [int(v) for v in caixa])

if __name__ == '__main__':
    monta(json.load(open(sys.argv[1], encoding='utf-8')))
