#!/usr/bin/env python3
"""Maquetes de 3 modelos de thumb (1280x720) com arte do L4 só como exemplo."""
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance, ImageOps
import math

IMG = '/home/claude/longos2/L4/hf/assets/img/'
ANTON = '/home/claude/longos2/base/assets/fonts/Anton-Regular.ttf'
W, H = 1280, 720
ROSA, ROXO, AMAR, BRANCO = (255, 64, 170), (196, 82, 255), (255, 212, 0), (255, 255, 255)

def F(s): return ImageFont.truetype(ANTON, s)

def cover(im, w, h, cx=0.5, cy=0.5, zoom=1.0):
    iw, ih = im.size
    s = max(w / iw, h / ih) * zoom
    im = im.resize((int(iw * s), int(ih * s)), Image.LANCZOS)
    x = int((im.width - w) * cx); y = int((im.height - h) * cy)
    return im.crop((x, y, x + w, y + h))

def texto(img, linhas, y0, x0=None, tam=150, alinha='left', sombra=True):
    d = ImageDraw.Draw(img)
    y = y0
    for txt, cor in linhas:
        f = F(tam)
        bb = d.textbbox((0, 0), txt, font=f, stroke_width=10)
        tw = bb[2] - bb[0]
        x = x0 if alinha == 'left' else (W - tw) // 2
        if sombra:
            sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
            ImageDraw.Draw(sh).text((x + 8, y + 10), txt, font=f, fill=(0, 0, 0, 200), stroke_width=12, stroke_fill=(0, 0, 0, 200))
            img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(6)))
            d = ImageDraw.Draw(img)
        d.text((x, y), txt, font=f, fill=cor, stroke_width=10, stroke_fill=(0, 0, 0))
        y += int(tam * 1.02)

def glow(img, cx, cy, r, cor, a=170):
    g = Image.new('RGBA', img.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).ellipse((cx - r, cy - r, cx + r, cy + r), fill=cor + (a,))
    img.alpha_composite(g.filter(ImageFilter.GaussianBlur(r // 2)))

def selo(img, txt='RAPVOZ · DOC', x=36, y=30):
    d = ImageDraw.Draw(img); f = F(34)
    bb = d.textbbox((0, 0), txt, font=f)
    d.rounded_rectangle((x, y, x + bb[2] + 36, y + bb[3] + 22), 14, fill=ROSA)
    d.text((x + 18, y + 6), txt, font=f, fill=BRANCO)

def polaroid(img, src, box, ang):
    x, y, w, h = box
    p = Image.new('RGBA', (w + 24, h + 24), BRANCO + (255,))
    p.paste(cover(src, w, h), (12, 12))
    p = p.rotate(ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new('RGBA', img.size, (0, 0, 0, 0))
    sh.paste((0, 0, 0, 160), (x + 10, y + 14, x + 10 + p.width, y + 14 + p.height), p)
    img.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    img.alpha_composite(p, (x, y))

def seta(img, p0, p1, cor=(255, 40, 40), larg=16):
    d = ImageDraw.Draw(img)
    d.line([p0, p1], fill=(0, 0, 0), width=larg + 10); d.line([p0, p1], fill=cor, width=larg)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0]); L = 46
    pts = [p1, (p1[0] - L * math.cos(ang - 0.5), p1[1] - L * math.sin(ang - 0.5)), (p1[0] - L * math.cos(ang + 0.5), p1[1] - L * math.sin(ang + 0.5))]
    d.polygon(pts, fill=cor, outline=(0, 0, 0))

def rotulo(img, txt):
    d = ImageDraw.Draw(img); f = F(30)
    d.rectangle((0, H - 46, W, H), fill=(0, 0, 0, 230))
    d.text((24, H - 42), txt, font=f, fill=AMAR)

def fundo(cor1, cor2):
    g = Image.new('RGBA', (W, H))
    for x in range(W):
        t = x / W
        ImageDraw.Draw(g).line([(x, 0), (x, H)], fill=tuple(int(cor1[i] * (1 - t) + cor2[i] * t) for i in range(3)) + (255,))
    return g

def recorte_rosto(src, w, h, cx, cy, zoom):
    im = cover(src, w, h, cx, cy, zoom).convert('RGBA')
    # máscara com borda suave à esquerda
    m = Image.new('L', (w, h), 255)
    for x in range(160):
        ImageDraw.Draw(m).line([(x, 0), (x, h)], fill=int(255 * x / 160))
    im.putalpha(m)
    return ImageEnhance.Contrast(ImageEnhance.Color(im).enhance(1.35)).enhance(1.15)

face = Image.open(IMG + 'L4_P10.jpg').convert('RGB')
jovem = Image.open(IMG + 'L4_P5.jpg').convert('RGB')
palco = Image.open(IMG + 'L4_P14.jpg').convert('RGB')
sarau = Image.open(IMG + 'L4_P8.jpg').convert('RGB')
cd = Image.open(IMG + 'L4_9.jpg').convert('RGB')
bairro = Image.open(IMG + 'L4_3.jpg').convert('RGB')

# ---------- A: CLOSE + FRASE GIGANTE ----------
a = fundo((40, 8, 60), (120, 20, 90))
glow(a, 900, 300, 330, ROSA, 150)
a.alpha_composite(recorte_rosto(face, 720, 720, 0.97, 0.05, 1.55), (560, 0))
polaroid(a, cd, (60, 120, 250, 170), -6)
polaroid(a, sarau, (300, 150, 250, 170), 5)
seta(a, (470, 330), (650, 250))
selo(a)
texto(a, [('SÓ 500', BRANCO), ('CÓPIAS', AMAR)], 340, x0=50, tam=160)
rotulo(a, 'A · ROSTO GRANDE + 2 IMAGENS DO VÍDEO + SETA')

# ---------- B: ANTES × DEPOIS ----------
b = Image.new('RGBA', (W, H))
esq = ImageOps.grayscale(cover(jovem, 700, H, 0.35, 0.3, 1.25)).convert('RGBA')
dir_ = ImageEnhance.Color(cover(palco, 760, H, 0.7, 0.3, 1.35)).enhance(1.4).convert('RGBA')
b.alpha_composite(dir_, (520, 0))
m = Image.new('L', (700, H), 0)
ImageDraw.Draw(m).polygon([(0, 0), (700, 0), (560, H), (0, H)], fill=255)
b.paste(esq, (0, 0), m)
# rasgo de papel
pts = []
for i in range(0, H + 1, 24):
    t = i / H
    pts.append((700 - 140 * t + (14 if (i // 24) % 2 else -14), i))
ImageDraw.Draw(b).line(pts, fill=BRANCO, width=14)
glow(b, 1000, 250, 260, ROXO, 110)
selo(b)
d = ImageDraw.Draw(b); f = F(52)
for x, y, t, c in ((40, 110, '2006', BRANCO), (1080, 110, '2011', AMAR)):
    d.rounded_rectangle((x - 12, y - 6, x + 150, y + 70), 12, fill=(0, 0, 0, 210))
    d.text((x + 6, y), t, font=f, fill=c)
seta(b, (470, 240), (760, 200), cor=AMAR)
texto(b, [('DE 500 CÓPIAS', BRANCO), ('AO PRÊMIO', AMAR)], 380, tam=130, alinha='center')
rotulo(b, 'B · ANTES × DEPOIS COM RASGO + ANOS + SETA')

# ---------- C: MOSAICO + ROSTO ----------
c = fundo((10, 10, 20), (70, 10, 70))
glow(c, 1000, 330, 300, ROSA, 120)
c.alpha_composite(recorte_rosto(face, 640, 720, 0.97, 0.05, 1.55), (640, 0))
d = ImageDraw.Draw(c)
cards = [bairro, sarau, cd, palco]
for i, src in enumerate(cards):
    x = 50 + (i % 2) * 270; y = 105 + (i // 2) * 165
    t = cover(src, 250, 150).convert('RGBA')
    d.rounded_rectangle((x - 5, y - 5, x + 255, y + 155), 14, fill=BRANCO)
    c.alpha_composite(t, (x, y))
d = ImageDraw.Draw(c); f = F(40)
d.rounded_rectangle((50, 30, 520, 86), 28, fill=AMAR)
d.text((72, 32), 'A HISTÓRIA COMPLETA', font=f, fill=(0, 0, 0))
texto(c, [('O DISCO QUE', BRANCO), ('MUDOU TUDO', ROSA)], 405, x0=40, tam=128)
rotulo(c, 'C · MOSAICO DE CENAS DO VÍDEO + ROSTO + ETIQUETA')

out = []
for nome, im in (('A', a), ('B', b), ('C', c)):
    p = f'/mnt/user-data/outputs/thumb_modelo_{nome}.jpg'
    im.convert('RGB').save(p, quality=90); out.append(p)
# prancha
pr = Image.new('RGB', (1280, 2160 + 40), (20, 20, 20))
for i, im in enumerate((a, b, c)):
    pr.paste(im.convert('RGB'), (0, i * 740))
pr.resize((640, 1100)).save('/mnt/user-data/outputs/thumb_modelos.jpg', quality=88)
print(out)
