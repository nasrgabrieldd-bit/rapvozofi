# Renderizador "Mito ou Fato?" (estilo dossiê em retícula): papel creme, pontos de retícula, manchetes com
# sombra fora de registro, provas recortadas em retícula e carimbos MITO/FATO que batem com tremor.
# uso: python3 dossie.py roteiro.json narracao_tempos.json audio_mix.wav saida.mp4 [--quadros t1,t2,...]
import json, sys, math, subprocess, re, numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageChops

W, H, FPS = 1920, 1080, 30
PAPER = (240, 230, 207); INK = (30, 34, 56); SHADOW = (74, 99, 200); HI = (242, 183, 5)
RED = (205, 52, 43); GREEN = (31, 128, 100)
FB = '/usr/share/fonts/truetype/google-fonts/ofl/bitter/Bitter[wght].ttf'
FA = '/usr/share/fonts/truetype/google-fonts/ofl/archivoblack/ArchivoBlack-Regular.ttf'
FM = '/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf'
FN = '/usr/share/fonts/truetype/google-fonts/ofl/anton/Anton-Regular.ttf'

def font(path, sz, w=None):
    f = ImageFont.truetype(path, sz)
    if w:
        try: f.set_variation_by_axes([w])
        except Exception: pass
    return f

def clamp(x, a=0, b=1): return max(a, min(b, x))
def back(x, s=1.9):
    x = clamp(x); x -= 1; return x * x * ((s + 1) * x + s) + 1
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)

rng = np.random.default_rng(7)

# ---------------------------------------------------------------- papel (fixo)
def make_paper():
    base = np.ones((H, W, 3), np.float32) * np.array(PAPER, np.float32)
    lo = rng.random((H // 60 + 2, W // 60 + 2)).astype(np.float32)
    lo = np.array(Image.fromarray((lo * 255).astype(np.uint8)).resize((W, H), Image.BICUBIC), np.float32) / 255
    base *= (0.95 + 0.06 * lo)[..., None]
    base *= (0.985 + 0.03 * rng.random((H, W)).astype(np.float32))[..., None]
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    r = np.sqrt(((xx - W / 2) / (W * .62)) ** 2 + ((yy - H / 2) / (H * .62)) ** 2)
    base *= (1 - 0.16 * np.clip(r - .55, 0, 1))[..., None]
    base[:, W // 2 - 1:W // 2 + 1] *= 0.975   # dobra central
    return Image.fromarray(np.clip(base, 0, 255).astype(np.uint8))

def halftone_field(w, h, dens, step=22, ang=15, k=0.68, color=SHADOW, ss=2):
    """dens(x, y) -> 0..1 em coordenadas da imagem; devolve RGBA com pontos."""
    im = Image.new('L', (w * ss, h * ss), 0); d = ImageDraw.Draw(im)
    a = math.radians(ang); ca, sa = math.cos(a), math.sin(a)
    R = int(math.hypot(w, h) / step) + 2
    for i in range(-R, R):
        for j in range(-R, R):
            x = w / 2 + (i * ca - j * sa) * step; y = h / 2 + (i * sa + j * ca) * step
            if -step < x < w + step and -step < y < h + step:
                v = dens(x, y)
                if v > 0.02:
                    r = v * step * k * ss
                    d.ellipse((x * ss - r, y * ss - r, x * ss + r, y * ss + r), fill=255)
    im = im.resize((w, h), Image.LANCZOS)
    out = Image.new('RGBA', (w, h), color + (0,)); out.putalpha(im); return out

def multiply(base, layer, alpha=1.0):
    """layer RGBA sobreposto em multiply."""
    b = np.asarray(base.convert('RGB'), np.float32); l = np.asarray(layer, np.float32)
    a = l[..., 3:4] / 255 * alpha; m = b * (l[..., :3] / 255)
    return Image.fromarray(np.clip(b * (1 - a) + m * a, 0, 255).astype(np.uint8))

# ---------------------------------------------------------------- prova em retícula
def prova(path, size=700, step=13):
    src = Image.open(path).convert('L')
    bb = ImageChops.invert(src).point(lambda v: 255 if v > 18 else 0).getbbox() or (0, 0) + src.size
    src = src.crop(bb); src.thumbnail((size, size), Image.LANCZOS)
    w, h = src.size; arr = np.asarray(src, np.float32) / 255
    def dens(x, y):
        xi, yi = int(clamp(x, 0, w - 1)), int(clamp(y, 0, h - 1))
        v = 1 - arr[yi, xi]; return clamp((v - 0.04) * 1.15) ** 0.9
    dots = halftone_field(w, h, dens, step=step, ang=45, k=0.72, color=INK)
    cor = halftone_field(w, h, lambda x, y: 0.55 * dens(x, y), step=step + 5, ang=15, k=0.7, color=SHADOW)
    pad = 46; card = Image.new('RGBA', (w + 2 * pad, h + 2 * pad + 60), (250, 245, 232, 255))
    cd = ImageDraw.Draw(card)
    cd.rectangle((0, 0, card.width - 1, card.height - 1), outline=INK, width=5)
    card.alpha_composite(cor, (pad + 8, pad + 8)); card.alpha_composite(dots, (pad, pad))
    return card

def fita(card, txt):
    """etiqueta de prova + fita adesiva no topo"""
    c = card.copy(); d = ImageDraw.Draw(c)
    f = font(FM, 30); tw = d.textlength(txt, font=f)
    d.rectangle((26, c.height - 66, 26 + tw + 30, c.height - 22), fill=INK)
    d.text((41, c.height - 63), txt, font=f, fill=PAPER)
    tape = Image.new('RGBA', (180, 48), (232, 214, 160, 210))
    tape = tape.rotate(-6, expand=True, resample=Image.BICUBIC)
    c.alpha_composite(tape, (c.width // 2 - 90, -6)); return c

# ---------------------------------------------------------------- tipografia
def wrap(txt, f, maxw):
    ws = txt.split(); lines = []; cur = ''
    for w_ in ws:
        t = (cur + ' ' + w_).strip()
        if f.getlength(t) <= maxw or not cur: cur = t
        else: lines.append(cur); cur = w_
    if cur: lines.append(cur)
    return lines

def headline_layer(txt, maxw, sz=96):
    f = font(FB, sz, 900)
    while True:
        lines = wrap(txt, f, maxw)
        if len(lines) <= 3 or sz < 60: break
        sz -= 6; f = font(FB, sz, 900)
    lh = int(sz * 1.1); words = []   # (palavra, x, y)
    for li, ln in enumerate(lines):
        x = 0
        for w_ in ln.split():
            words.append((w_, x, li * lh)); x += f.getlength(w_ + ' ')
    return f, words, len(lines) * lh

def draw_headline(img, f, words, x0, y0, t, t0, stagger=0.06):
    d = ImageDraw.Draw(img)
    for i, (w_, x, y) in enumerate(words):
        k = (t - t0 - i * stagger) / 0.32
        if k <= 0: continue
        dy = (1 - back(k)) * 70
        d.text((x0 + x + 8, y0 + y + 8 + dy), w_, font=f, fill=SHADOW)
    for i, (w_, x, y) in enumerate(words):
        k = (t - t0 - i * stagger) / 0.32
        if k <= 0: continue
        dy = (1 - back(k)) * 70
        d.text((x0 + x, y0 + y + dy), w_, font=f, fill=INK)

fSLIP = None
def slip(img, txt, x, y, k, rot_):
    global fSLIP
    if fSLIP is None: fSLIP = font(FM, 34)
    tw = int(fSLIP.getlength(txt)); w, h = tw + 56, 66
    im = Image.new('RGBA', (w + 10, h + 10), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((8, 8, w + 8, h + 8), fill=SHADOW + (255,))
    d.rectangle((0, 0, w, h), fill=(250, 245, 232, 255), outline=INK + (255,), width=4)
    cx = 26
    for i, part in enumerate(txt.split(' · ')):
        if i: d.text((cx, 13), ' · ', font=fSLIP, fill=INK); cx += fSLIP.getlength(' · ')
        col = RED if (i == 0 and ' · ' in txt) else INK
        d.text((cx, 13), part, font=fSLIP, fill=col); cx += fSLIP.getlength(part)
    im = im.rotate(rot_, expand=True, resample=Image.BICUBIC)
    img.alpha_composite(im, (int(x - (1 - back(k)) * 600), int(y)))

def stamp_img(txt, cor, sz=150):
    f = font(FA, sz); tw = int(f.getlength(txt)); pad = 34
    im = Image.new('RGBA', (tw + 2 * pad + 20, sz + 2 * pad + 30), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((6, 6, im.width - 6, im.height - 6), 26, outline=cor + (255,), width=12)
    d.rounded_rectangle((22, 22, im.width - 22, im.height - 22), 16, outline=cor + (255,), width=5)
    d.text((pad + 10, pad - 4), txt, font=f, fill=cor + (255,))
    a = np.asarray(im, np.float32)
    grain = (rng.random(a.shape[:2]) > 0.16).astype(np.float32)
    blot = np.array(Image.fromarray((rng.random((a.shape[0] // 9 + 1, a.shape[1] // 9 + 1)) * 255).astype(np.uint8))
                    .resize((a.shape[1], a.shape[0]), Image.BICUBIC), np.float32) / 255
    a[..., 3] *= grain * (0.72 + 0.28 * blot) * 0.93
    return Image.fromarray(a.astype(np.uint8))

def numeral(n, sz=560):
    f = font(FN, sz); txt = f'{n:02d}'; tw = int(f.getlength(txt))
    mask = Image.new('L', (tw + 40, sz + 120), 0); ImageDraw.Draw(mask).text((20, -20), txt, font=f, fill=255)
    dots = halftone_field(mask.width, mask.height, lambda x, y: 0.55, step=24, ang=30, k=0.7, color=SHADOW)
    a = np.asarray(dots, np.float32); a[..., 3] *= np.asarray(mask, np.float32) / 255
    return Image.fromarray(a.astype(np.uint8))

# ---------------------------------------------------------------- legenda (barra)
NUMRE = re.compile(r'^\d')
def chunks(fr):
    ws = fr['texto'].split(); n = len(ws)
    if n <= 8: parts = [ws]
    else:
        k = math.ceil(n / 7); per = math.ceil(n / k); parts = [ws[i:i + per] for i in range(0, n, per)]
    tot = sum(len(' '.join(p)) for p in parts); t = fr['ini']; out = []
    for p in parts:
        d = (fr['fim'] - fr['ini']) * len(' '.join(p)) / tot; out.append((t, t + d, p)); t += d
    return out

def caption(img, words, kpop):
    f = font(FA, 46); txt = ' '.join(words); tw = f.getlength(txt)
    bw, bh = tw + 70, 84; x = (W - bw) / 2; y = 948 + (1 - back(kpop)) * 40
    d = ImageDraw.Draw(img)
    d.rounded_rectangle((x + 8, y + 8, x + bw + 8, y + bh + 8), 42, fill=SHADOW)
    d.rounded_rectangle((x, y, x + bw, y + bh), 42, fill=INK)
    cx = x + 35
    for w_ in words:
        col = HI if (NUMRE.match(w_) or w_.strip('.,:').upper() in ('MITO', 'FATO')) else PAPER
        d.text((cx, y + 12), w_, font=f, fill=col); cx += f.getlength(w_ + ' ')

# ---------------------------------------------------------------- main
rot = json.load(open(sys.argv[1])); tem = json.load(open(sys.argv[2])); audio = sys.argv[3]; out = sys.argv[4]
only = [float(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 and sys.argv[5] == '--quadros' else None
DUR = tem['duracao'] + 0.6
EDIC = rot.get('edicao', 1)
paper = make_paper()
edge = halftone_field(W, H, lambda x, y: clamp(1.25 - min(x, W - x, y, H - y) / 170) * 0.55, step=24, ang=15, color=SHADOW)
paper = multiply(paper, edge, 0.5)
fHUD = font(FM, 28); fBIG = font(FB, 150, 900); fSUB = font(FA, 54)

cen = []
total_casos = sum(1 for c in rot['cenas'] if c['tipo'] == 'caso')
for c, tc in zip(rot['cenas'], tem['cenas']):
    e = {'c': c, 'ini': tc['ini'], 'fim': tc['fim'], 'frases': tc['frases']}
    e['card'] = fita(prova(c['img'], 620 if c['tipo'] == 'caso' else 680), f"PROVA {c['num']:02d}" if c['num'] else 'ARQUIVO RAPVOZ')
    if c['tipo'] == 'caso':
        e['hl'] = headline_layer(c['manchete'], 960, 118); e['num'] = numeral(c['num'])
        vt = [f for f in tc['frases'] if f['texto'].startswith('Veredito')]
        e['tv'] = vt[0]['ini'] if vt else tc['fim'] - 1.2
        e['stamp'] = stamp_img(c['veredito'], RED if c['veredito'] == 'MITO' else GREEN)
    cen.append(e)
# fim: miniaturas das provas com carimbo
casos = [e for e in cen if e['c']['tipo'] == 'caso']
mini = []
for e in casos:
    TW = int(min(380, (W - 200) / len(casos) - 50)); m = e['card'].copy(); m.thumbnail((TW, int(TW * 1.16)), Image.LANCZOS)
    s = e['stamp'].copy(); s.thumbnail((int(TW * .8), int(TW * .42)), Image.LANCZOS); s = s.rotate(-9, expand=True, resample=Image.BICUBIC)
    mini.append((m, s, e['c'].get('curto', '')))
cuts = [e['ini'] for e in cen[1:]]
shakes = [(e['tv'], 22, 0.45) for e in casos]

def shake(t):
    dx = dy = 0
    for t0, a, d in shakes:
        k = (t - t0) / d
        if 0 <= k < 1: amp = a * (1 - k) ** 2; dx += amp * math.sin(t * 91); dy += amp * math.cos(t * 77)
    return int(dx), int(dy)

def wipe(img, t):
    for tc in cuts:
        k = (t - (tc - 0.22)) / 0.44
        if 0 <= k <= 1:
            d = ImageDraw.Draw(img); g = 80
            for gx in range(0, W + g, g):
                for gy in range(0, H + g, g):
                    delay = (gx / W + gy / H) * 0.18
                    kk = clamp((k - delay) / 0.64)
                    r = 62 * math.sin(math.pi * kk)
                    if r > 1: d.ellipse((gx - r, gy - r, gx + r, gy + r), fill=INK)

def hud(img, e, t):
    d = ImageDraw.Draw(img)
    chip = f'MITO OU FATO? · Nº {EDIC:02d}'
    tw = d.textlength(chip, font=fHUD); d.rectangle((64, 52, 64 + tw + 36, 100), fill=INK)
    d.text((82, 58), chip, font=fHUD, fill=PAPER)
    if e['c']['tipo'] == 'caso':
        s = f"CASO {e['c']['num']:02d}/{total_casos:02d}"; d.text((82, 112), s, font=fHUD, fill=INK)
    r = 'RAPVOZ'; tw = d.textlength(r, font=fHUD)
    d.text((W - 64 - tw, 58), r, font=fHUD, fill=INK)
    if int(t * 2) % 2 == 0: d.ellipse((W - 64 - tw - 34, 66, W - 64 - tw - 14, 86), fill=RED)

def frame(t):
    e = cen[0]
    for x in cen:
        if t >= x['ini'] - 0.0001: e = x
    img = paper.copy().convert('RGBA'); c = e['c']; lt = t - e['ini']; d = ImageDraw.Draw(img)
    sx, sy = shake(t)
    if c['tipo'] == 'abre':
        card = e['card']; k = 1
        x = 1050; y = 140
        cr = card.rotate(4, expand=True, resample=Image.BICUBIC); img.alpha_composite(cr, (x, y))
        for i, (txt, yy) in enumerate([('MITO', 230), ('OU FATO?', 400)]):
            kk = 1
            if kk > 0:
                d.text((100 + 10, yy + 10 + (1 - kk) * 80), txt, font=fBIG, fill=SHADOW)
                d.text((100, yy + (1 - kk) * 80), txt, font=fBIG, fill=INK)
        ks = 1
        if ks > 0:
            s = f'Nº {EDIC:02d} · AS FERRAMENTAS DO RAP' if EDIC == 1 else rot.get('subtitulo', '')
            s = rot.get('subtitulo', s); tw = d.textlength(s, font=fSUB)
            d.rectangle((100, 610 + (1 - ks) * 40, 100 + tw + 40, 690 + (1 - ks) * 40), fill=HI)
            d.text((120, 618 + (1 - ks) * 40), s, font=fSUB, fill=INK)
    elif c['tipo'] == 'caso':
        n = e['num']; kn = back(lt / 0.5)
        img.alpha_composite(n, (40, int(H - n.height + 140 + (1 - kn) * 300)))
        f, words, hh = e['hl']; draw_headline(img, f, words, 100, 200, t, e['ini'] + 0.15)
        for j, (fi, nt) in enumerate(c.get('notas', [])):
            if fi < len(e['frases']):
                t0 = e['frases'][fi]['ini']
                if t >= t0: slip(img, nt, 100, 200 + hh + 40 + j * 92, (t - t0) / 0.4, [1.2, -0.8, 0.6][j % 3])
        card = e['card']; k = back((lt - 0.35) / 0.45)
        if k > 0:
            z = 1 + 0.05 * clamp(lt / max(1, e['fim'] - e['ini']))
            cr = card.resize((int(card.width * z), int(card.height * z)), Image.BICUBIC).rotate(-3, expand=True, resample=Image.BICUBIC)
            img.alpha_composite(cr, (int(1480 - cr.width / 2), int(150 + (1 - k) * 950)))
        tv = e['tv']
        if t >= tv:
            a = (t - tv); sc = 2.6 - 1.6 * clamp(a / 0.09) ** 2 if a < 0.09 else 1 + 0.05 * math.exp(-a * 9) * math.cos(a * 40)
            st = e['stamp']; st = st.resize((int(st.width * sc * 1.25), int(st.height * sc * 1.25)), Image.BICUBIC)
            st = st.rotate(-10, expand=True, resample=Image.BICUBIC)
            img.alpha_composite(st, (int(1460 - st.width / 2), int(560 - st.height / 2)))
    else:  # fim
        kk = back(lt / 0.4)
        s = 'CASO ENCERRADO'; f = font(FB, 110, 900)
        d.text((100 + 8, 120 + 8 + (1 - kk) * 60), s, font=f, fill=SHADOW); d.text((100, 120 + (1 - kk) * 60), s, font=f, fill=INK)
        for i, (m, st, man) in enumerate(mini):
            ki = back((lt - 0.4 - i * 0.35) / 0.4)
            if ki <= 0: continue
            x = int(80 + i * (W - 160) / len(mini)); y = int(300 + (1 - ki) * 700)
            mr = m.rotate([-3, 2, -2, 3][i % 4], expand=True, resample=Image.BICUBIC); img.alpha_composite(mr, (x, y))
            if man:
                fl = font(FA, 34 if len(mini) <= 4 else 30); ls = wrap(man, fl, (W - 160) / len(mini) - 30)
                for li, ln in enumerate(ls): d.text((x + 10, y + mr.height + 18 + li * 44), ln, font=fl, fill=INK)
            ks = (lt - 0.75 - i * 0.35)
            if ks > 0:
                sc = 2.2 - 1.2 * clamp(ks / 0.09) ** 2 if ks < 0.09 else 1
                s2 = st.resize((max(1, int(st.width * sc)), max(1, int(st.height * sc))), Image.BICUBIC)
                img.alpha_composite(s2, (int(x + mr.width / 2 - s2.width / 2), int(y + mr.height * 0.62 - s2.height / 2)))
    hud(img, e, t)
    # legenda
    cur = None
    for x in cen:
        for fr in x['frases']:
            for a, b, ws in chunks(fr):
                if a - 0.05 <= t < b + 0.1: cur = (a, ws)
    if cur: caption(img, cur[1], (t - cur[0]) / 0.25)
    # pó de impressão
    for _ in range(140):
        x, y = rng.integers(0, W), rng.integers(0, H); r = rng.random() * 2.2
        d.ellipse((x - r, y - r, x + r, y + r), fill=PAPER if rng.random() < .7 else INK)
    wipe(img, t)
    out = img.convert('RGB')
    if sx or sy: out = ImageChops.offset(out, sx, sy)
    for e2 in casos:   # clarão no carimbo
        a = t - e2['tv']
        if 0 <= a < 0.3: out = Image.blend(out, Image.new('RGB', (W, H), (255, 255, 255)), 0.45 * (1 - a / 0.3))
    return out

if only:
    for i, t in enumerate(only): frame(t).save(f'{out}_q{i}.jpg', quality=88)
    sys.exit()
N = int(DUR * FPS)
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                      '-c:a', 'aac', '-b:a', '192k', '-shortest', out], stdin=subprocess.PIPE)
for i in range(N):
    p.stdin.write(frame(i / FPS).tobytes())
    if i % 300 == 0: print(i, '/', N, flush=True)
p.stdin.close(); p.wait(); print('ok', out)
