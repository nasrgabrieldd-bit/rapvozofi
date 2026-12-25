"""Plano genérico do LONGO 16:9: lê <LONG_DIR>/spec.json.
spec = {"cenas": [{"c": 0, "p": 0, "bg": "img:L1_1" | "vid:l1_3" | "blobs" | "dados", "tr": "whip|flash|cor|up|iris|glitch",
                   "els": [{"k": "big", "t": "LINHA|LINHA", "w": "palavra", "x": "L|R|C", "y": 180, "size": 120, "hi": ["X"]}, ...]}]}
Elementos: big, tag, mono, stamp, card (t, s), pills (items=[[texto, palavra]]), num (a, b, pre, suf), notif (t, s), print (t = nome do png), lower (t, s)."""
import json, os


def plano(g):
    globals().update(g)
    S = json.load(open(H + '/spec.json'))
    cs = S['cenas']; trs = ['whip', 'flash', 'cor', 'up']
    XS = {'L': 120, 'R': 1000, 'C': 260}

    def X(e, w=800):
        x = e.get('x', 'L')
        return XS.get(x, x) if isinstance(x, str) else x

    import os as _os
    ultimo = None
    imgs_ord = [c['bg'][4:] for c in cs if c['bg'].startswith('img:')]
    for i, c in enumerate(cs):
        cc, p = c['c'], c['p']
        t0 = 0 if i == 0 else F(cc, p)
        t1 = F(cs[i + 1]['c'], cs[i + 1]['p']) if i + 1 < len(cs) else DUR
        kind, _, nm = c['bg'].partition(':')
        if kind == 'img':
            ultimo = nm
            fundo = bg_img(nm + '.jpg', t0, t1, z0=1.04, z1=1.14, dark=c.get('dark', 0.35))
        elif kind == 'vid':
            g_ = f'linear-gradient(180deg,rgba(11,9,16,.55) 0%,rgba(11,9,16,.15) 35%,rgba(11,9,16,.2) 65%,rgba(11,9,16,.75) 100%)'
            fundo = f'<div class="full" style="overflow:hidden;background:{PRETO}">{vid(nm, t0, t1, 1920, 1080)}</div><div class="full" style="background:{g_}"></div>'
        else:
            # cena de dados: a imagem mais próxima, desfocada e escura, com as manchas por cima
            ref = ultimo or (imgs_ord[0] if imgs_ord else None)
            if ref and _os.path.exists(f'{H}/hf/assets/img/{ref}_blur.jpg'):
                fundo = bg_img(ref + '_blur.jpg', t0, t1, z0=1.02, z1=1.08, dark=0.1) + f'<div class="full" style="opacity:.55">{bg_blobs(t0, t1)}</div>'
            else:
                fundo = bg_blobs(t0, t1)
        ent = None if i == 0 else (c.get('tr') or trs[i % len(trs)])
        cena(t0 - (0 if i == 0 else E), ent, fundo)
        for e in c.get('els', []):
            t = F(cc, p, e['w']) if e.get('w') else (t0 + 0.3 if i else 0.4)
            k = e['k']; y = e.get('y', 180); x = X(e)
            if k == 'big':
                big(e['t'].split('|'), t, x, y, size=e.get('size', 120), hi=set(e.get('hi', [])))
            elif k == 'tag':
                pop(f'<div style="font-family:RVMono;font-weight:700;font-size:30px;color:#fff;background:{PRETO};padding:8px 18px;border:3px solid {ROSA};display:inline-block">{e["t"]}</div>', t, x, y, s='pop')
            elif k == 'mono':
                pop(f'<div style="font-family:RVMono;font-weight:700;font-size:{e.get("size", 34)}px;color:#fff;letter-spacing:2px;text-shadow:0 3px 8px rgba(0,0,0,.7)">{e["t"]}</div>', t, x, y, frm=0.9)
            elif k == 'stamp':
                stamp(e['t'], t, e.get('cx', 1450 if e.get('x', 'R') == 'R' else 560), y, size=e.get('size', 96))
            elif k == 'card':
                inner = f'<div style="font-family:RVAnton;font-size:{e.get("size", 70)}px;line-height:1.05;color:{ROSA}">{e["t"]}</div>' + \
                        (f'<div style="font-family:RVMont;font-weight:800;font-size:36px;line-height:1.2;color:#141018;margin-top:8px">{e["s"]}</div>' if e.get('s') else '')
                pop(card(inner, 'width:780px;box-sizing:border-box'), t, x, y, rot=e.get('rot', 0), frm=0.85, s='pop')
            elif k == 'pills':
                for j, (txt, wd) in enumerate(e['items']):
                    tt = F(cc, p, wd) if wd else t
                    pop(pill(txt, size=e.get('size', 42)), tt, x, y + j * 105, rot=(-1.5, 1.5)[j % 2], s='pop')
            elif k == 'num':
                pop(counter(e['a'], e['b'], t, e.get('dur', 1.6), f'font-family:RVAnton;font-size:{e.get("size", 190)}px;line-height:1;color:{ROSA};text-shadow:0 8px 0 rgba(0,0,0,.45)',
                            fmt=e.get('fmt', 'mil'), pre=e.get('pre', ''), suf=e.get('suf', '')), t - 0.05, x, y, frm=0.9)
            elif k == 'notif':
                pop(notif(e['t'], e.get('s', ''), w=760), t, x, y, frm=0.8, s='ding')
            elif k == 'print':
                w = e.get('w_px', 1100)
                pop(f'<div style="background:#fff;padding:18px;border-radius:10px;box-shadow:0 40px 90px rgba(0,0,0,.65)"><img src="assets/img/prints/{e["t"]}.png" style="width:100%;display:block"></div>',
                    t, e.get('px', 960 - w // 2), y, rot=e.get('rot', -2), frm=1.3, w=w, dur=0.28, ease='expo.out', s='shutter')
            elif k == 'lower':
                lower(e['t'], e.get('s', ''), t, x=x, y=e.get('y', 760))
