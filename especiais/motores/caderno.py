# Renderizador "Caderno do Rap" (sketchnote): uma página de anotações em papel pontilhado, escrita enquanto a voz fala.
# Caneta preta, marcador cinza para sombra e um amarelo só para o que importa. A câmera passeia pela página e no fim mostra tudo.
# uso: python3 caderno.py roteiro.json narracao_tempos.json audio.wav saida.mp4 [--quadros t1,t2]
import json, sys, math, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont

W, H, FPS = 1920, 1080, 30
PW, PH = 3600, 2025
PAPER = (251, 250, 246); INK = (30, 30, 34); NOTE = (91, 88, 82); DOT = (214, 210, 200)
YEL = (255, 205, 40); GREY = (205, 204, 210); GREY2 = (170, 170, 180)
FK = '/root/.fonts/Kalam-Bold.ttf'; FKR = '/root/.fonts/Kalam-Regular.ttf'; FP = '/root/.fonts/PatrickHand-Regular.ttf'
_fc = {}
def font(p, s):
    k = (p, s)
    if k not in _fc: _fc[k] = ImageFont.truetype(p, s)
    return _fc[k]
def clamp(x, a=0, b=1): return max(a, min(b, x))
def eio(x): x = clamp(x); return x * x * (3 - 2 * x)

rot = json.load(open(sys.argv[1])); tem = json.load(open(sys.argv[2])); audio = sys.argv[3]; out = sys.argv[4]
only = [float(x) for x in sys.argv[6].split(',')] if len(sys.argv) > 6 and sys.argv[5] == '--quadros' else None
HOLD = 5.0; DUR = tem['duracao'] + HOLD; EDIC = rot.get('edicao', 1)

# ---------------------------------------------------------------- traço de caneta (com tremor fixo)
def wob(pts, seed, amp=2.2):
    r = np.random.default_rng(seed); out = []
    ph = r.random(3) * 6.28
    acc = 0
    for i, (x, y) in enumerate(pts):
        if i: acc += math.hypot(x - pts[i - 1][0], y - pts[i - 1][1])
        d = amp * (math.sin(acc / 37 + ph[0]) + .5 * math.sin(acc / 11 + ph[1]) + .25 * math.sin(acc / 4 + ph[2]))
        out.append((x + d * .6, y + d))
    return out
def dense(pts, step=6):
    o = []
    for (a, b), (c, d) in zip(pts, pts[1:]):
        n = max(1, int(math.hypot(c - a, d - b) / step))
        for k in range(n): o.append((a + (c - a) * k / n, b + (d - b) * k / n))
    o.append(pts[-1]); return o
def pen(d, pts, seed, w=5, col=INK):
    p = wob(dense(pts), seed); d.line(p, fill=col, width=w, joint='curve')
    p2 = wob(dense(pts), seed + 7, 2.8); d.line(p2, fill=col + (120,) if len(col) == 3 else col, width=max(1, int(w * .55)))
def circle_pts(cx, cy, r, n=48, a0=0, a1=6.2832): return [(cx + r * math.cos(a0 + (a1 - a0) * i / n), cy + r * math.sin(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]
def box_pts(x0, y0, x1, y1): return [(x0, y0), (x1, y0), (x1, y1), (x0, y1), (x0, y0)]

# ---------------------------------------------------------------- ícones simples desenhados à mão
def icone(nome, size=260, seed=1):
    im = Image.new('RGBA', (size, size), (0, 0, 0, 0)); d = ImageDraw.Draw(im); s = size / 260
    S = lambda pts: [v * s for v in pts] if not isinstance(pts[0], tuple) else [(x * s, y * s) for x, y in pts]
    def shade(poly): d.polygon(S(poly), fill=GREY + (255,))
    if nome == 'tenis':
        shade([(30, 190), (230, 190), (230, 210), (30, 210)])
        pen(d, S([(30, 200), (30, 150), (70, 120), (120, 110), (150, 150), (230, 165), (235, 195), (30, 200)]), seed)
        for i in range(3): pen(d, S([(85 + i * 18, 125 + i * 6), (110 + i * 18, 140 + i * 6)]), seed + i, 4)
        pen(d, S([(30, 205), (235, 205)]), seed + 9, 4)
    elif nome == 'pandeiro':
        d.ellipse(S([75, 75, 205, 205]), fill=GREY + (255,))
        pen(d, S(circle_pts(130, 130, 95)), seed); pen(d, S(circle_pts(130, 130, 70)), seed + 1, 4)
        for k in range(6):
            a = k * 1.047; x, y = 130 + 82 * math.cos(a), 130 + 82 * math.sin(a); pen(d, S(circle_pts(x, y, 9, 16)), seed + k + 3, 3)
    elif nome == 'tambor':
        shade([(55, 95), (205, 95), (205, 215), (55, 215)])
        pen(d, S(circle_pts(130, 90, 78, 48, 0, 6.29)), seed)
        pen(d, S([(52, 90), (52, 210)]), seed + 1); pen(d, S([(208, 90), (208, 210)]), seed + 2)
        pen(d, S(circle_pts(130, 210, 78, 24, 0, 3.15)), seed + 3)
        for x in (70, 110, 150, 190): pen(d, S([(x, 105), (x + 20, 200)]), seed + x, 3)
        pen(d, S([(170, 40), (230, 10)]), seed + 11, 6); pen(d, S([(90, 40), (30, 10)]), seed + 12, 6)
    elif nome == 'disco':
        d.ellipse(S([40, 40, 220, 220]), fill=GREY + (255,))
        pen(d, S(circle_pts(130, 130, 100)), seed); pen(d, S(circle_pts(130, 130, 34)), seed + 1, 4)
        d.ellipse(S([96, 96, 164, 164]), fill=YEL + (210,))
        for r in (55, 70, 85): pen(d, S(circle_pts(130, 130, r, 20, .3, 1.5)), seed + r, 2)
        pen(d, S(circle_pts(130, 130, 5, 10)), seed + 5, 3)
    elif nome == 'microfone':
        d.ellipse(S([85, 25, 175, 115]), fill=GREY + (255,))
        pen(d, S(circle_pts(130, 70, 46)), seed)
        for k in range(-2, 3): pen(d, S([(130 + k * 16, 30), (130 + k * 16, 110)]), seed + k + 5, 2)
        pen(d, S([(112, 116), (118, 215), (142, 215), (148, 116)]), seed + 1)
        pen(d, S([(130, 215), (130, 240), (180, 250), (230, 235)]), seed + 2, 4)
    return im

# ---------------------------------------------------------------- página
def make_paper():
    im = Image.new('RGB', (PW, PH), PAPER); d = ImageDraw.Draw(im)
    for y in range(18, PH, 30):
        for x in range(18, PW, 30): d.ellipse((x - 1.6, y - 1.6, x + 1.6, y + 1.6), fill=DOT)
    a = np.asarray(im, np.float32) * (0.985 + 0.03 * np.random.default_rng(2).random((PH, PW, 1)))
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))

def text_img(txt, f, col=INK, pad=12):
    w = int(f.getlength(txt)) + 2 * pad; asc, desc = f.getmetrics(); h = asc + desc + 2 * pad
    im = Image.new('RGBA', (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).text((pad, pad), txt, font=f, fill=col); return im

def swash(w, h=34, seed=1):
    im = Image.new('RGBA', (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = np.random.default_rng(seed)
    for k in range(4):
        y = 10 + k * h / 4 + r.random() * 4
        d.line(wob([(10, y), (w + 10, y + r.random() * 6 - 3)], seed + k, 1.5), fill=YEL + (150,), width=int(h / 2.6))
    return im

# elementos: (t0, t1, img, x, y, modo)  modo: 'write' revela da esquerda p/ direita, 'pop' aparece de uma vez (marcador), 'draw' revela de cima
EL = []
def add(t0, dur, img, x, y, modo='write'): EL.append([t0, t0 + dur, img, int(x), int(y), modo])
def wdur(txt, cps=24): return clamp(len(txt) / cps, .35, 2.6)

cen = []
for c, tc in zip(rot['cenas'], tem['cenas']): cen.append({'c': c, 'ini': tc['ini'], 'fim': tc['fim'], 'fr': tc['frases']})
notas = [e for e in cen if e['c']['tipo'] == 'nota']
CELLS = [(0, 490), (1200, 490), (2400, 490), (0, 1265), (1200, 1265), (2400, 1265)]
CW, CH = 1200, 760
# título da página (no começo, já escrito no quadro 0 para segurar a retenção)
fT = font(FK, 170); fS = font(FK, 86); fN = font(FP, 56); fH = font(FK, 104); fL = font(FP, 60); fB = font(FK, 68)
ab = cen[0]
t_head = text_img(f'CADERNO DO RAP #{EDIC}', fT)
sw = swash(t_head.width - 20, 46, 3)
add(-1, .01, sw, 1800 - t_head.width / 2 + 10, 135, 'pop'); add(-1, .01, t_head, 1800 - t_head.width / 2, 40)
st = text_img(ab['c']['titulo'], fS, NOTE)
add(-1, .01, st, 1800 - st.width / 2, 215)
hk = rot.get('gancho_tela')
if hk:
    hi = text_img(hk, font(FKR, 66), NOTE); add(-1, .01, hi, 1800 - hi.width / 2, 330)
    ar = Image.new('RGBA', (90, 60), (0, 0, 0, 0)); pen(ImageDraw.Draw(ar), [(10, 30), (75, 30), (55, 12), (75, 30), (55, 48)], 5, 4); add(-1, .01, ar, 1800 - hi.width / 2 - 110, 360, 'pop')
for i, e in enumerate(notas):
    c = e['c']; cx, cy = CELLS[i]; t0 = e['ini'] + .15; seed = 10 * (i + 1)
    badge = Image.new('RGBA', (170, 170), (0, 0, 0, 0)); bd = ImageDraw.Draw(badge)
    bd.ellipse((14, 14, 156, 156), fill=YEL + (215,)); pen(bd, circle_pts(85, 85, 70), seed)
    nt = str(c['num']); bd.text((85 - fH.getlength(nt) / 2, 14), nt, font=fH, fill=INK)
    add(t0, .4, badge, cx + 40, cy + 10, 'draw')
    tt = text_img(c['titulo'], fH); add(t0 + .35, wdur(c['titulo'], 14), tt, cx + 220, cy + 10)
    add(t0 + .35 + wdur(c['titulo'], 14), .3, swash(tt.width - 30, 36, seed), cx + 230, cy + 100, 'write')
    lg = text_img('⌖ ' + c['lugar'], fN, NOTE) if False else text_img(c['lugar'], fN, NOTE)
    pin = Image.new('RGBA', (40, 56), (0, 0, 0, 0)); pd = ImageDraw.Draw(pin)
    pd.ellipse((6, 4, 34, 32), fill=GREY2); pen(pd, [(20, 52), (8, 26), (20, 4), (32, 26), (20, 52)], seed + 4, 3)
    add(t0 + .8, .2, pin, cx + 230, cy + 150, 'pop'); add(t0 + .8, wdur(c['lugar']), lg, cx + 272, cy + 136)
    ic = icone(c['icone'], 250, seed); add(t0 + 1.0, .8, ic, cx + CW - 300, cy + 225, 'draw')
    used = {}
    y = cy + 230
    for k, (fi, txt) in enumerate(c['linhas']):
        fi = min(fi, len(e['fr']) - 1); ts = e['fr'][fi]['ini'] + .2 + used.get(fi, 0)
        sz = 60
        while font(FP, sz).getlength('• ' + txt) > 790 and sz > 44: sz -= 2
        im = text_img('• ' + txt, font(FP, sz)); add(ts, wdur(txt), im, cx + 70, y); used[fi] = used.get(fi, 0) + wdur(txt) + .25
        y += 86
    if c.get('destaque'):
        fi, txt = c['destaque']; fi = min(fi, len(e['fr']) - 1); ts = max(e['fr'][fi]['ini'] + .3 + used.get(fi, 0), 0)
        ti = text_img(txt, fB); bw, bh = ti.width + 50, ti.height + 30
        bx = Image.new('RGBA', (bw + 30, bh + 30), (0, 0, 0, 0)); dd = ImageDraw.Draw(bx)
        dd.rounded_rectangle((14, 14, bw + 14, bh + 14), 18, fill=GREY)
        dd.rounded_rectangle((4, 4, bw + 4, bh + 4), 18, fill=PAPER)
        dd.rectangle((18, bh - 20, bw - 10, bh - 4), fill=YEL + (170,))
        pen(dd, box_pts(4, 4, bw + 4, bh + 4), seed + 20, 5)
        bx.alpha_composite(ti, (28, 14))
        add(ts, .9, bx, cx + 60, y + 10, 'write')
# bloco final (célula 6)
fimc = cen[-1]; cx, cy = CELLS[5]; t0 = fimc['ini'] + .3
ft = text_img(fimc['c']['titulo'], font(FK, 92)); add(t0, 1.0, ft, cx + 600 - ft.width / 2, cy + 90)
add(t0 + 1.0, .4, swash(ft.width - 30, 40, 99), cx + 600 - ft.width / 2 + 10, cy + 180, 'write')
for k, s in enumerate(['Qual nome não pode faltar', 'na próxima página?']):
    im = text_img(s, font(FP, 60)); add(fimc['fr'][min(1, len(fimc['fr']) - 1)]['ini'] + k * .8, 1.0, im, cx + 600 - im.width / 2, cy + 300 + k * 76)
arr = Image.new('RGBA', (300, 120), (0, 0, 0, 0)); ad = ImageDraw.Draw(arr)
ad.polygon([(10, 40), (210, 40), (210, 10), (290, 60), (210, 110), (210, 80), (10, 80)], fill=YEL + (200,))
pen(ad, [(10, 40), (210, 40), (210, 10), (290, 60), (210, 110), (210, 80), (10, 80), (10, 40)], 77, 4)
add(fimc['fr'][-1]['ini'], .6, arr, cx + 450, cy + 470, 'write')
lab = text_img('comenta!', font(FK, 58)); add(fimc['fr'][-1]['ini'] + .5, .6, lab, cx + 470, cy + 590)
RV = text_img('RAPVOZ', font(FK, 60), NOTE); add(-1, .01, RV, PW - RV.width - 60, 40, 'pop')
EL.sort(key=lambda e: e[0])

paper = make_paper()

def reveal(img, k, modo):
    if modo == 'pop' or k >= 1: return img
    if k <= 0: return None
    w, h = img.size
    if modo == 'draw':
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rectangle((0, 0, w, int(h * k)), fill=255)
    else:
        m = Image.new('L', (w, h), 0); ImageDraw.Draw(m).rectangle((0, 0, int(w * k), h), fill=255)
    a = img.split()[3]; out = img.copy(); out.putalpha(Image.fromarray(np.minimum(np.asarray(a), np.asarray(m)))); return out

base = paper.convert('RGBA'); done = 0
def page_at(t, seq=True):
    global base, done
    if not seq: b = paper.convert('RGBA'); dn = 0
    else: b, dn = base, done
    while dn < len(EL) and EL[dn][1] <= t:
        e = EL[dn]; b.alpha_composite(e[2], (e[3], e[4])); dn += 1
    if seq: base, done = b, dn
    pg = b.copy()
    for e in EL[dn:]:
        if e[0] >= t: continue
        im = reveal(e[2], (t - e[0]) / (e[1] - e[0]), e[5])
        if im is not None: pg.alpha_composite(im, (e[3], e[4]))
    return pg

# câmera: (cx, cy, largura de visão em unidades da página)
def cam_for(i):
    cx, cy = CELLS[i]; return (cx + CW / 2, cy + CH / 2, 1480)
TITLE = (1800, 260, 1800); ALL = (1800, 1012, 3600)
KEYS = [(0, TITLE)]
for i, e in enumerate(notas): KEYS.append((e['ini'] - .2, cam_for(i)))
KEYS.append((fimc['ini'] - .2, cam_for(5))); KEYS.append((fimc['fr'][-1]['ini'] - .3, ALL))
def camera(t):
    cur = KEYS[0][1]
    for k, (tk, c) in enumerate(KEYS):
        if t >= tk:
            prev = KEYS[k - 1][1] if k else c; u = eio((t - tk) / 1.1); cur = tuple(p + (q - p) * u for p, q in zip(prev, c))
            if k: cur = (cur[0], cur[1], cur[2] * (1 + .10 * math.sin(math.pi * clamp((t - tk) / 1.1))))
    cx, cy, vw = cur
    if t > KEYS[1][0] + 1.1:   # respiração lenta
        cx += 12 * math.sin(t * .35); vw *= 1 - .025 * math.sin(t * .21)
    return cx, cy, vw

fC = font(FP, 50)
def legenda(img, t):
    cur = None
    for e in cen:
        for fr in e['fr']:
            ws = fr['texto'].split(); n = len(ws)
            parts = [ws] if n <= 9 else [ws[i:i + math.ceil(n / math.ceil(n / 8))] for i in range(0, n, math.ceil(n / math.ceil(n / 8)))]
            tot = sum(len(' '.join(p)) for p in parts); a = fr['ini']
            for p in parts:
                d = (fr['fim'] - fr['ini']) * len(' '.join(p)) / tot
                if a - .05 <= t < a + d + .1: cur = ' '.join(p)
                a += d
    if not cur: return
    d = ImageDraw.Draw(img); tw = fC.getlength(cur); bw = tw + 80; x = (W - bw) / 2; y = 968
    d.rectangle((x + 6, y + 6, x + bw + 6, y + 82), fill=(200, 198, 190))
    d.rectangle((x, y, x + bw, y + 76), fill=(255, 253, 247), outline=(60, 60, 64), width=2)
    tape = Image.new('RGBA', (110, 34), (190, 190, 196, 170)).rotate(-12, expand=True)
    img.paste(tape, (int(x - 30), int(y - 18)), tape)
    d.text((x + 40, y + 6), cur, font=fC, fill=INK)

def frame(t, seq=True):
    pg = page_at(t, seq)
    cx, cy, vw = camera(t); vh = vw * 9 / 16
    x0 = clamp(cx - vw / 2, 0, PW - vw); y0 = clamp(cy - vh / 2, 0, PH - vh)
    img = pg.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.BILINEAR).convert('RGB')
    legenda(img, t); return img

if only:
    for i, t in enumerate(only): frame(t, False).save(f'{out}_q{i}.jpg', quality=88)
    sys.exit()
N = int(DUR * FPS)
p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                      '-i', audio, '-map', '0:v', '-map', '1:a', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p',
                      '-c:a', 'aac', '-b:a', '192k', '-shortest', out], stdin=subprocess.PIPE)
for i in range(N):
    p.stdin.write(frame(i / FPS).tobytes())
    if i % 300 == 0: print(i, '/', N, flush=True)
p.stdin.close(); p.wait(); print('ok', out)
