# Transições do RapVoz (YouTube 16:9): capítulos e gancho de abertura em papel rasgado.
# Substitui a faixa preta: o capítulo entra como uma tira rasgada na cor do quadro que
# atravessa a tela, e o gancho é uma folha de papel creme presa com fita.
import random, math
from PIL import Image, ImageDraw, ImageFilter, ImageFont

W, H = 1920, 1080
CREME = (244, 235, 221)


def ease_out(x):
    x = max(0.0, min(1.0, x)); return 1 - (1 - x) ** 3


def ease_in(x):
    x = max(0.0, min(1.0, x)); return x ** 3


def _perimetro(w, h, amp, step, rnd, rasga=(True, True, True, True)):
    """pontos do contorno de um retângulo com bordas rasgadas (topo, direita, base, esquerda)"""
    pts = []
    def lado(p0, p1, normal, on):
        n = max(2, int(math.dist(p0, p1) / step)); off = 0
        for i in range(n):
            t = i / n
            x = p0[0] + (p1[0] - p0[0]) * t; y = p0[1] + (p1[1] - p0[1]) * t
            if on:
                off = max(-amp, min(amp, off + rnd.uniform(-amp * .75, amp * .75)))
                x += normal[0] * off; y += normal[1] * off
            pts.append((x, y))
    lado((0, 0), (w, 0), (0, 1), rasga[0]); lado((w, 0), (w, h), (1, 0), rasga[1])
    lado((w, h), (0, h), (0, 1), rasga[2]); lado((0, h), (0, 0), (1, 0), rasga[3])
    return pts


def papel_rasgado(w, h, cor, seed=1, amp=10, step=13, rasga=(True, True, True, True),
                  retícula=True, borda=CREME, sombra=True):
    """folha/tira de papel rasgado com borda de fibra clara, retícula e sombra suave"""
    rnd = random.Random(seed); pad = 50
    im = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    ext = [(x + pad, y + pad) for x, y in _perimetro(w, h, amp * 1.2, step, rnd, rasga)]
    inn = [(x + pad, y + pad) for x, y in _perimetro(w, h, amp, step, random.Random(seed + 7), rasga)]
    # recolhe um pouco o miolo para a fibra branca aparecer só nas bordas rasgadas
    cx, cy = pad + w / 2, pad + h / 2
    inn = [(cx + (x - cx) * (1 - 9 / max(w, 1)) if rasga[1] or rasga[3] else x,
            cy + (y - cy) * (1 - 12 / max(h, 1)) if rasga[0] or rasga[2] else y) for x, y in inn]
    m_ext = Image.new('L', im.size, 0); ImageDraw.Draw(m_ext).polygon(ext, fill=255)
    m_in = Image.new('L', im.size, 0); ImageDraw.Draw(m_in).polygon(inn, fill=255)
    if sombra:
        sh = m_ext.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * .55))
        som = Image.new('RGBA', im.size, (0, 0, 0, 255)); som.putalpha(sh)
        im.alpha_composite(som, (6, 14))
    fib = Image.new('RGBA', im.size, borda + (255,)); fib.putalpha(m_ext); im.alpha_composite(fib)
    cam = Image.new('RGBA', im.size, cor + (255,))
    if retícula:
        dots = Image.new('L', im.size, 0); d = ImageDraw.Draw(dots); s = 16
        for yy in range(0, im.height, s):
            for xx in range(0, im.width, s):
                k = max(0.0, (xx / im.width) - 0.35) / 0.65  # mais denso para a direita
                r = s * 0.42 * k
                if r > 0.6:
                    ox = (s / 2) if (yy // s) % 2 else 0
                    d.ellipse((xx + ox - r, yy - r, xx + ox + r, yy + r), fill=255)
        escuro = tuple(int(c * .78) for c in cor)
        cam.paste(Image.new('RGBA', im.size, escuro + (255,)), (0, 0), dots)
    cam.putalpha(m_in); im.alpha_composite(cam)
    return im


def fita(w=150, h=42, ang=0, seed=3):
    rnd = random.Random(seed)
    t = Image.new('RGBA', (w, h), (236, 226, 196, 175)); d = ImageDraw.Draw(t)
    for x in range(0, w, 6):  # serrilhado nas pontas
        d.rectangle((x, 0, x + 2, rnd.randint(0, 4)), fill=(0, 0, 0, 0))
        d.rectangle((x, h - rnd.randint(0, 4), x + 2, h), fill=(0, 0, 0, 0))
    return t.rotate(ang, expand=True, resample=Image.BICUBIC)


def _linhas(txt, f, maxw, maxl):
    words = txt.split(); best = None
    for n in range(1, maxl + 1):
        per = math.ceil(len(words) / n); ls = [' '.join(words[i:i + per]) for i in range(0, len(words), per)]
        if all(f.getlength(l) <= maxw for l in ls): best = ls; break
    return best


def cartao_capitulo(num, titulo, cor, txtcor, f_anton, f_bebas, seed=1):
    """camada 1920x1080 com a tira do capítulo (inclinada) e a etiqueta CAPÍTULO N"""
    titulo = titulo.upper(); f = None; ls = None
    for sz in range(128, 70, -6):
        f = ImageFont.truetype(f_anton, sz); ls = _linhas(titulo, f, 1500, 2)
        if ls: break
    ls = ls or [titulo]; lh = int(f.size * 1.08); th = lh * len(ls)
    hs = th + 200
    tira = papel_rasgado(W + 300, hs, cor, seed=seed, rasga=(True, False, True, False))
    d = ImageDraw.Draw(tira); y = (tira.height - th) // 2 + 18
    sh = (0, 0, 0, 150) if txtcor[0] > 128 else (255, 255, 255, 90)
    for l in ls:
        x = (tira.width - f.getlength(l)) / 2
        d.text((x + 4, y + 5), l, font=f, fill=sh); d.text((x, y), l, font=f, fill=txtcor); y += lh
    tira = tira.rotate(-2.2, expand=True, resample=Image.BICUBIC)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    lay.alpha_composite(tira, ((W - tira.width) // 2, (H - tira.height) // 2))
    # etiqueta de papel creme com o número do capítulo, presa com fita
    fb = ImageFont.truetype(f_bebas, 58); s = f'CAPÍTULO {num}'
    tw = int(fb.getlength(s)) + 70
    et = papel_rasgado(tw, 92, CREME, seed=seed + 3, amp=5, step=9, retícula=False, borda=(255, 252, 245))
    ImageDraw.Draw(et).text((50 + 35, 50 + 14), s, font=fb, fill=(17, 17, 17, 255))
    et = et.rotate(3.5, expand=True, resample=Image.BICUBIC)
    ex, ey = 230, (H - tira.height) // 2 - 20
    lay.alpha_composite(et, (ex, ey))
    lay.alpha_composite(fita(130, 38, -32, seed), (ex + 18, ey + 20))
    return lay


def folha_gancho(txt, cor, f_anton, seed=2):
    """folha creme rasgada com o gancho em letra escura, sublinhado na cor do quadro e duas fitas"""
    txt = txt.upper(); f = None; ls = None
    for sz in range(140, 76, -6):
        f = ImageFont.truetype(f_anton, sz); ls = _linhas(txt, f, 1440, 2)
        if ls: break
    ls = ls or [txt]; lh = int(f.size * 1.06); th = lh * len(ls)
    wmax = max(f.getlength(l) for l in ls)
    fw, fh = int(wmax + 170), int(th + 150)
    fo = papel_rasgado(fw, fh, CREME, seed=seed, amp=8, retícula=False, borda=(255, 252, 245))
    d = ImageDraw.Draw(fo); y = 50 + 58
    for l in ls:
        x = (fo.width - f.getlength(l)) / 2; d.text((x, y), l, font=f, fill=(15, 15, 17, 255)); y += lh
    ul = int(min(wmax, f.getlength(ls[-1]))); ux = (fo.width - ul) // 2
    d.rectangle((ux, y + 6, ux + ul, y + 20), fill=cor + (255,))
    fo = fo.rotate(-1.5, expand=True, resample=Image.BICUBIC)
    lay = Image.new('RGBA', (W, H), (0, 0, 0, 0)); x0, y0 = (W - fo.width) // 2, (H - fo.height) // 2
    lay.alpha_composite(fo, (x0, y0))
    lay.alpha_composite(fita(170, 46, 28, seed), (x0 + 40, y0 + 34))
    lay.alpha_composite(fita(170, 46, -24, seed + 1), (x0 + fo.width - 230, y0 + 30))
    return lay


_DIM = {}
def escurecer(im, a):
    """escurece a cena por trás (0 a 1, em 12 níveis cacheados) com vinheta suave"""
    k = int(round(max(0, min(1, a)) * 12))
    if k == 0: return
    if k not in _DIM:
        v = Image.new('L', (W, H), 0); d = ImageDraw.Draw(v)
        for i in range(40):
            t = i / 40; d.ellipse((-W * .25 + W * .25 * t, -H * .35 + H * .3 * t, W * 1.25 - W * .25 * t, H * 1.35 - H * .3 * t), fill=int(255 * (0.55 - 0.25 * t)))
        v = v.filter(ImageFilter.GaussianBlur(60)).point(lambda x: int(x * k / 12))
        l = Image.new('RGBA', (W, H), (6, 6, 8, 255)); l.putalpha(v); _DIM[k] = l
    im.alpha_composite(_DIM[k])


def colar_deslocado(im, lay, dx, dy=0):
    dx, dy = int(dx), int(dy)
    if dx >= W or dx <= -W: return
    sx, tx = (0, dx) if dx >= 0 else (-dx, 0)
    sy, ty = (0, dy) if dy >= 0 else (-dy, 0)
    im.alpha_composite(lay, (tx, ty), (sx, sy))


def anima_capitulo(im, lay, dt, T):
    """entra deslizando da esquerda (0,5 s), respira, sai para a direita (0,4 s)"""
    ent, sai = 0.5, 0.4
    if dt < ent: x = -W * (1 - ease_out(dt / ent)); dim = ease_out(dt / ent)
    elif dt > T - sai: u = ease_in((dt - (T - sai)) / sai); x = W * u; dim = 1 - u
    else: x = 18 * ((dt - ent) / max(.1, T - ent - sai)); dim = 1
    escurecer(im, 0.95 * dim)
    colar_deslocado(im, lay, x, 0)


_GSC = {}
def anima_gancho(im, lay, t, T, tamanho_ini=True):
    """o gancho já está inteiro no 1º quadro; sai subindo e esmaecendo (0,3 s)"""
    sai = 0.3
    if t < T: escurecer(im, 0.8); colar_deslocado(im, lay, 0, -int(6 * t)); return
    u = ease_in((t - T) / sai)
    if u >= 1: return
    escurecer(im, 0.8 * (1 - u))
    k = int(u * 10)
    if k not in _GSC:
        l2 = lay.copy(); l2.putalpha(l2.getchannel('A').point(lambda v: int(v * (1 - k / 10)))); _GSC[k] = l2
    colar_deslocado(im, _GSC[k], 0, -int(6 * T) - int(140 * u))
