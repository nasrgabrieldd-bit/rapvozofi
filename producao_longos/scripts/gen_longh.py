"""Gera a composição HyperFrames de um LONGO 16:9 (LONG_DIR=/home/claude/longos2/LN) a partir de tempos.json + spec.json.
Fundos: ilustrações (L..) ou vídeos reais em molduras; sobreposições ancoradas nas palavras da fala.
Também grava cues.json (efeitos sonoros) para a mixagem."""
import json, math, re, os
H = os.environ['LONG_DIR']
T = json.load(open(f'{H}/tempos.json'))
P = T['pars']; DUR = T['duracao']
ROXO, ROSA, CREME, PRETO, VERDE = '#C452FF', '#FF40AA', '#F3EEE6', '#0B0910', '#3BE38C'
html, js, cues = [], [], []
uid = [0]
def nid(p='e'):
    uid[0] += 1; return f'{p}{uid[0]}'
def r3(x): return round(x, 3)
def sfx(t, n, g=1.0): cues.append([r3(t), n, g])
def limpa(w): return re.sub(r'[^\wÀ-ÿ-]', '', w).lower()

def par(c, p): return next(x for x in P if x['cap'] == c and x['p'] == p)
def at(c, p, key=None, off=0.0):
    """tempo absoluto: início do parágrafo, da frase N ('s2') ou da 1ª palavra que começa com key"""
    x = par(c, p)
    if key is None: return x['ini'] + off
    ws = x['words']
    if isinstance(key, str) and key.startswith('s') and key[1:].isdigit():
        n = int(key[1:]); k = 0
        if n == 0: return ws[0]['ini'] + off
        for i, w in enumerate(ws):
            if re.search(r'[.?!]$', w['w']):
                k += 1
                if k == n and i + 1 < len(ws): return ws[i + 1]['ini'] + off
        return ws[-1]['ini'] + off
    kk = key.lower()
    for w in ws:
        if limpa(w['w']).startswith(kk): return w['ini'] + off
    raise KeyError((c, p, key))

# ---------------- peças ----------------
def pop(inner, t, x, y, rot=0, frm=0.3, w=None, z=10, dur=0.32, ease='back.out(2)', s=None):
    i = nid('p')
    sw = f'width:{w}px;' if w else ''
    html.append(f'<div id="{i}" class="abs" style="left:{x}px;top:{y}px;{sw}z-index:{z};opacity:0">{inner}</div>')
    js.append(f'tl.fromTo("#{i}",{{opacity:0,scale:{frm},rotation:{rot*2},filter:"blur(12px)"}},{{opacity:1,scale:1,rotation:{rot},filter:"blur(0px)",duration:{dur},ease:"{ease}"}},{r3(t)});')
    if s: sfx(t, s)
    return i

def out(i, t, d=0.18):
    js.append(f'tl.to("#{i}",{{opacity:0,filter:"blur(8px)",duration:{d},ease:"power2.in",immediateRender:false}},{r3(t)});')

def stamp(text, t, cx, cy, color=ROSA, rot=-8, size=96, z=14):
    i = nid('st')
    html.append(f'<div class="abs" style="left:{cx}px;top:{cy}px;width:0;height:0;z-index:{z}"><div id="{i}" style="position:absolute;left:0;top:0;translate:-50% -50%;opacity:0;'
                f'font-family:RVAnton;font-size:{size}px;color:{color};border:9px solid {color};padding:2px 26px;letter-spacing:3px;line-height:1.12;white-space:nowrap;background:rgba(11,9,16,.45)">{text}</div></div>')
    js.append(f'tl.fromTo("#{i}",{{opacity:0,scale:2.3,rotation:{rot}}},{{opacity:1,scale:1,rotation:{rot},duration:0.14,ease:"power2.in"}},{r3(t)});')
    sfx(t, 'stamp')
    return i

def big(lines, t, x, y, size=120, color='#fff', hi=None, z=12, stagger=0.12, s='pop'):
    """linhas grandes, entrando palavra a palavra com desfoque"""
    i = nid('bg'); spans = []
    for li, ln in enumerate(lines):
        ws = []
        for wi, w in enumerate(ln.split()):
            wid = nid('bw'); c = ROSA if (hi and w.strip('.,?!').upper() in hi) else color
            ws.append(f'<span id="{wid}" style="display:inline-block;color:{c};opacity:0">{w}</span>')
            js.append(f'tl.fromTo("#{wid}",{{opacity:0,filter:"blur(10px)",y:18}},{{opacity:1,filter:"blur(0px)",y:0,duration:0.16,ease:"power3.out"}},{r3(t + (li * 2 + wi) * stagger)});')
        spans.append(' '.join(ws))
    html.append(f'<div id="{i}" class="abs" style="left:{x}px;top:{y}px;z-index:{z};font-family:RVAnton;font-size:{size}px;line-height:1.02;text-shadow:0 8px 0 rgba(0,0,0,.45)">{"<br>".join(spans)}</div>')
    if s: sfx(t, s, 0.7)
    return i

def draw(d, t, dur=0.4, color=ROSA, w=10, z=13):
    i = nid('dr')
    html.append(f'<svg class="full" viewBox="0 0 1920 1080" style="overflow:visible;z-index:{z}"><path id="{i}" d="{d}" pathLength="100" fill="none" stroke="{color}" stroke-width="{w}" '
                f'stroke-linecap="round" stroke-linejoin="round" style="stroke-dasharray:100 120;stroke-dashoffset:110"/></svg>')
    js.append(f'tl.fromTo("#{i}",{{strokeDashoffset:110}},{{strokeDashoffset:0,duration:{dur},ease:"power2.inOut",autoRound:false}},{r3(t)});')
    sfx(t, 'whip', 0.5)
    return i

def circ(cx, cy, rx, ry):
    pts = []
    for k in range(41):
        a = -2.6 + (k / 40) * math.pi * 2.15; kk = 1 + 0.04 * math.sin(k * 1.7)
        pts.append(f'{cx + math.cos(a)*rx*kk:.1f},{cy + math.sin(a)*ry*kk:.1f}')
    return 'M' + ' L'.join(pts)

def counter(a, b, t, dur, style, fmt='mil', pre='', suf=''):
    i = nid('ct')
    js.append(f'(function(){{const o={{v:{a}}};tl.fromTo(o,{{v:{a}}},{{v:{b},duration:{dur},ease:"power3.out",'
              f'onUpdate:()=>{{const el=document.getElementById("{i}");if(el)el.textContent="{pre}"+fmt_{fmt}(o.v)+"{suf}";}}}},{r3(t)});}})();')
    n = max(6, int(dur * 9))
    for k in range(n): sfx(t + dur * (1 - (1 - k / n) ** 2), 'count', 0.5)
    v = f'{a:,}'.replace(',', '.') if fmt == 'mil' else str(a)
    return f'<span id="{i}" style="{style}">{pre}{v}{suf}</span>'

def card(inner, style=''):
    return f'<div style="background:{CREME};color:#141018;border-radius:30px;padding:28px 34px;box-shadow:0 30px 60px rgba(0,0,0,.45);{style}">{inner}</div>'

def notif(title, body, w=700):
    return (f'<div style="width:{w}px;background:rgba(243,238,230,.97);border-radius:28px;padding:20px 24px;display:flex;gap:20px;align-items:center;box-shadow:0 20px 50px rgba(0,0,0,.5)">'
            f'<div style="width:80px;height:80px;border-radius:20px;background:{ROSA};flex:none;display:flex;align-items:center;justify-content:center">'
            f'<svg width="44" height="44" viewBox="0 0 46 46"><path d="M6,10 h34 v22 h-20 l-10,8 v-8 h-4 z" fill="#fff"/></svg></div>'
            f'<div style="font-family:RVMont;color:#141018"><div style="font-weight:900;font-size:32px">{title}</div>'
            f'<div style="font-weight:600;font-size:28px;opacity:.75;line-height:1.25">{body}</div></div></div>')

def lower(title, sub, t, x=120, y=700):
    i = nid('lw')
    html.append(f'<div id="{i}" class="abs" style="left:{x}px;top:{y}px;z-index:15;clip-path:inset(0 100% 0 0)">'
                f'<div style="background:{ROSA};color:#fff;font-family:RVAnton;font-size:50px;padding:4px 22px;display:inline-block">{title}</div>'
                f'<div style="background:{PRETO};color:#fff;font-family:RVMono;font-size:28px;padding:8px 22px;margin-top:6px;display:table">{sub}</div></div>')
    js.append(f'tl.fromTo("#{i}",{{clipPath:"inset(0 100% 0 0)"}},{{clipPath:"inset(0 0% 0 0)",duration:0.32,ease:"expo.out"}},{r3(t)});')
    sfx(t, 'whip', 0.6)
    return i

def pill(text, c=CREME, fg='#141018', w=None, size=44):
    sw = f'width:{w}px;' if w else ''
    return f'<div style="background:{c};color:{fg};font-family:RVMont;font-weight:900;font-size:{size}px;padding:18px 32px;border-radius:60px;box-shadow:0 16px 40px rgba(0,0,0,.45);{sw}text-align:center">{text}</div>'

def quote(words_t, style, src):
    out_ = []
    for w, tt in words_t:
        i = nid('qw')
        js.append(f'tl.fromTo("#{i}",{{opacity:0.12,filter:"blur(4px)"}},{{opacity:1,filter:"blur(0px)",duration:0.13,ease:"power2.out"}},{r3(tt)});')
        out_.append(f'<span id="{i}" style="opacity:.12">{w}</span>')
    return (f'<div style="font-family:RVAnton;font-size:150px;line-height:.55;color:{ROSA}">“</div><div style="{style}">' + ' '.join(out_) +
            f'</div><div style="font-family:RVMono;font-size:26px;opacity:.6;margin-top:18px">{src}</div>')

def quote_from(c, p, first, last, src, x, y, w=900, size=54):
    x_ = par(c, p); ws = x_['words']
    i0 = next(k for k, ww in enumerate(ws) if limpa(ww['w']).startswith(first))
    i1 = next(k for k in range(i0, len(ws)) if limpa(ws[k]['w']).startswith(last))
    wt = [(ws[k]['w'], ws[k]['ini']) for k in range(i0, i1 + 1)]
    wt[0] = ('“' + wt[0][0][0].upper() + wt[0][0][1:], wt[0][1]); wt[-1] = (wt[-1][0].rstrip('.,') + '.”', wt[-1][1])
    return pop(card(quote(wt, f'font-family:RVMont;font-weight:900;font-size:{size}px;line-height:1.15', src), f'width:{w}px'), wt[0][1] - 0.35, x, y, rot=-1.5, frm=0.85, s='whip')

def sticker(src, t, x, y, h=600, rot=0, z=11):
    return pop(f'<img src="assets/img/{src}" style="height:{h}px;filter:drop-shadow(0 20px 30px rgba(0,0,0,.6))">', t, x, y, rot=rot, frm=0.6, z=z, s='pop')

# ---------------- fundos e molduras ----------------
LAY = []  # (t0, t1, html_fundo)
def bg_img(src, t0, t1, z0=1.06, z1=1.18, dx=-30, dy=-10, dark=0.35, oy='50%'):
    i = nid('im'); d = min(t1, DUR - 0.2) - t0
    js.append(f'tl.fromTo("#{i}",{{scale:{z0},x:0,y:0}},{{scale:{z1},x:{dx},y:{dy},duration:{r3(max(0.5,d))},ease:"none"}},{r3(t0)});')
    g = f'linear-gradient(180deg,rgba(11,9,16,{dark+0.25}) 0%,rgba(11,9,16,{dark*0.4}) 30%,rgba(11,9,16,{dark*0.5}) 60%,rgba(11,9,16,{dark+0.4}) 100%)'
    return (f'<div class="full" style="overflow:hidden;background:{PRETO}"><img id="{i}" src="assets/img/{src}" style="position:absolute;left:0;top:0;width:1920px;height:1080px;object-fit:cover;transform-origin:50% {oy}"></div>'
            f'<div class="full" style="background:{g}"></div>')

def bg_blobs(t0, t1, ca=ROXO, cb=ROSA, base='#14081F'):
    i1, i2 = nid('bl'), nid('bl'); d = min(t1, DUR - 0.2) - t0
    js.append(f'tl.fromTo("#{i1}",{{x:-200,y:-100}},{{x:260,y:140,duration:{r3(max(0.5,d))},ease:"sine.inOut"}},{r3(t0)});')
    js.append(f'tl.fromTo("#{i2}",{{x:220,y:80}},{{x:-260,y:-120,duration:{r3(max(0.5,d))},ease:"sine.inOut"}},{r3(t0)});')
    return (f'<div class="full" style="background:{base};overflow:hidden"><div id="{i1}" class="abs" style="left:-100px;top:-200px;width:1200px;height:1200px;border-radius:50%;background:radial-gradient(circle,{ca}bb 0%,transparent 65%)"></div>'
            f'<div id="{i2}" class="abs" style="left:900px;top:100px;width:1300px;height:1300px;border-radius:50%;background:radial-gradient(circle,{cb}99 0%,transparent 65%)"></div></div>')

def bg_tex(t0, t1):
    return bg_img('L30.jpg', t0, t1, z0=1.02, z1=1.08, dark=0.2)

def vid(name, t0, t1, w, h):
    i = nid('vd')
    html_ = (f'<video id="{i}" class="clip" src="assets/v/{name}.mp4" muted playsinline data-start="{r3(t0)}" data-duration="{r3(min(t1, DUR) - t0)}" '
             f'data-track-index="2" style="position:absolute;left:0;top:0;width:{w}px;height:{h}px;object-fit:cover"></video>')
    return html_

def frame(kind, name, t0, t1, x=None, y=None, cap='', rot=0):
    """moldura com vídeo real; devolve html posicionado e registra entrada + som"""
    f = nid('fr')
    if kind == 'tv':
        x = 420 if x is None else x; y = 150 if y is None else y
        inner = (f'<div style="position:relative;width:1080px;height:700px;border-radius:60px;background:linear-gradient(160deg,#2c2533,#120f16);box-shadow:0 40px 80px rgba(0,0,0,.6),inset 0 0 0 4px #3a3345;">'
                 f'<div style="position:absolute;left:50px;top:50px;width:860px;height:600px;border-radius:70px/50px;overflow:hidden;background:#000">'
                 f'<div id="{f}s" style="position:absolute;inset:0;transform-origin:50% 50%">{vid(name, t0, t1, 860, 600)}'
                 f'<div style="position:absolute;inset:0;background:repeating-linear-gradient(0deg,rgba(0,0,0,.28) 0 2px,transparent 2px 5px)"></div>'
                 f'<div style="position:absolute;inset:0;background:radial-gradient(ellipse,transparent 55%,rgba(0,0,0,.6) 100%)"></div></div></div>'
                 f'<div style="position:absolute;right:40px;top:120px;width:70px;height:70px;border-radius:50%;background:#4a4152"></div>'
                 f'<div style="position:absolute;right:40px;top:230px;width:70px;height:70px;border-radius:50%;background:#4a4152"></div>'
                 f'<div style="position:absolute;right:52px;top:360px;width:46px;height:200px;background:repeating-linear-gradient(0deg,#4a4152 0 6px,transparent 6px 14px)"></div></div>')
        js.append(f'tl.fromTo("#{f}s",{{scaleY:0.01,scaleX:0.6,filter:"brightness(4)"}},{{scaleY:1,scaleX:1,filter:"brightness(1)",duration:0.35,ease:"expo.out"}},{r3(t0 + 0.15)});')
        sfx(t0 + 0.1, 'tvon')
        ent = ('y', 60)
    elif kind == 'polaroid':
        x = 560 if x is None else x; y = 110 if y is None else y
        inner = (f'<div style="position:relative;background:#f5f1ea;padding:26px 26px 100px;box-shadow:0 30px 60px rgba(0,0,0,.55);transform:rotate({rot or -3}deg)">'
                 f'<div style="position:relative;width:800px;height:450px;overflow:hidden">{vid(name, t0, t1, 800, 450)}</div>'
                 f'<div style="position:absolute;left:0;right:0;bottom:22px;text-align:center;font-family:RVMarker;font-size:44px;color:#222">{cap}</div>'
                 f'<div style="position:absolute;left:-30px;top:-14px;width:160px;height:44px;background:rgba(255,64,170,.55);transform:rotate(-20deg)"></div>'
                 f'<div style="position:absolute;right:-30px;top:-10px;width:160px;height:44px;background:rgba(196,82,255,.55);transform:rotate(18deg)"></div></div>')
        sfx(t0 + 0.05, 'shutter'); ent = ('drop', -900)
    elif kind == 'phone':
        x = 760 if x is None else x; y = 95 if y is None else y
        inner = (f'<div style="position:relative;width:420px;height:800px;border-radius:58px;background:#121016;border:10px solid #2A2433;box-shadow:0 40px 80px rgba(0,0,0,.6);overflow:hidden">'
                 f'<div style="position:absolute;inset:0;overflow:hidden">{vid(name, t0, t1, 420, 800)}</div>'
                 f'<div style="position:absolute;left:50%;top:16px;width:120px;height:30px;margin-left:-60px;border-radius:20px;background:#000"></div></div>')
        sfx(t0 + 0.05, 'ding', 0.7); ent = ('up', 900)
    elif kind == 'rec':
        x = 0; y = 0
        inner = (f'<div style="position:relative;width:1920px;height:1080px;overflow:hidden">{vid(name, t0, t1, 1920, 1080)}'
                 f'<div style="position:absolute;inset:0;background:rgba(40,0,60,.18)"></div>'
                 f'<div style="position:absolute;left:150px;top:150px;width:80px;height:80px;border-left:8px solid #fff;border-top:8px solid #fff"></div>'
                 f'<div style="position:absolute;right:150px;top:150px;width:80px;height:80px;border-right:8px solid #fff;border-top:8px solid #fff"></div>'
                 f'<div style="position:absolute;left:150px;bottom:190px;width:80px;height:80px;border-left:8px solid #fff;border-bottom:8px solid #fff"></div>'
                 f'<div style="position:absolute;right:150px;bottom:190px;width:80px;height:80px;border-right:8px solid #fff;border-bottom:8px solid #fff"></div>'
                 f'<div style="position:absolute;left:260px;top:165px;font-family:RVMono;font-weight:700;font-size:40px;color:#fff"><span id="{f}r" style="color:#ff3b3b">●</span> REC</div></div>')
        js.append(f'tl.fromTo("#{f}r",{{opacity:1}},{{keyframes:{{opacity:[0,1,0,1,0,1,0,1]}},duration:{r3(min(8, t1 - t0))},ease:"none"}},{r3(t0)});')
        sfx(t0 + 0.02, 'click'); ent = ('punch', 0)
    elif kind == 'janela':
        x = 160 if x is None else x; y = 120 if y is None else y
        inner = (f'<div style="width:1000px;border-radius:22px;overflow:hidden;background:#1c1822;box-shadow:0 30px 70px rgba(0,0,0,.6)">'
                 f'<div style="height:56px;display:flex;align-items:center;gap:14px;padding:0 22px;background:#2a2433">'
                 f'<span style="width:18px;height:18px;border-radius:50%;background:#ff5f57"></span><span style="width:18px;height:18px;border-radius:50%;background:#febc2e"></span>'
                 f'<span style="width:18px;height:18px;border-radius:50%;background:#28c840"></span><span style="margin-left:20px;font-family:RVMono;font-size:24px;color:#cfc8d8">{cap or name + ".mp4"}</span></div>'
                 f'<div style="position:relative;width:1000px;height:562px;overflow:hidden">{vid(name, t0, t1, 1000, 562)}</div></div>')
        sfx(t0, 'whoosh'); ent = ('x', -1300)
    else:  # rasgado
        x = 540 if x is None else x; y = 140 if y is None else y
        pts = []
        for k in range(0, 41):
            pts.append(f'{k*2.5}% {2 + 3*abs(math.sin(k*2.3))}%')
        for k in range(40, -1, -1):
            pts.append(f'{k*2.5}% {98 - 3*abs(math.sin(k*1.7))}%')
        inner = (f'<div style="position:relative;width:920px;height:560px;filter:drop-shadow(0 25px 35px rgba(0,0,0,.6));transform:rotate({rot or 2}deg)">'
                 f'<div style="position:absolute;inset:0;background:#efe9df;clip-path:polygon({",".join(pts)})"></div>'
                 f'<div style="position:absolute;left:24px;top:30px;width:872px;height:500px;overflow:hidden;clip-path:polygon({",".join(pts)})">{vid(name, t0, t1, 872, 500)}</div></div>')
        sfx(t0, 'rip'); ent = ('y', 80)
    wid = nid('fw')
    hh = f'<div id="{wid}" class="abs" style="left:{x}px;top:{y}px;z-index:8;opacity:0">{inner}</div>'
    k, v = ent
    if k == 'y': js.append(f'tl.fromTo("#{wid}",{{opacity:0,y:{v}}},{{opacity:1,y:0,duration:0.4,ease:"expo.out"}},{r3(t0)});')
    if k == 'drop': js.append(f'tl.fromTo("#{wid}",{{opacity:1,y:{v},rotation:-12}},{{opacity:1,y:0,rotation:0,duration:0.55,ease:"back.out(1.4)"}},{r3(t0)});')
    if k == 'up': js.append(f'tl.fromTo("#{wid}",{{opacity:1,y:{v}}},{{opacity:1,y:0,duration:0.45,ease:"expo.out"}},{r3(t0)});')
    if k == 'x': js.append(f'tl.fromTo("#{wid}",{{opacity:1,x:{v},filter:"blur(16px)"}},{{opacity:1,x:0,filter:"blur(0px)",duration:0.35,ease:"expo.out"}},{r3(t0)});')
    if k == 'punch': js.append(f'tl.fromTo("#{wid}",{{opacity:1,scale:1.2}},{{opacity:1,scale:1,duration:0.35,ease:"expo.out"}},{r3(t0)});')
    return hh

# ---------------- cenas ----------------
SC = []  # (t0, entrada, fundo_html, lista_html_extra)
def cena(t0, ent, fundo, *extras, cor=ROXO):
    SC.append([t0, ent, fundo, list(extras), cor, len(html)])  # elementos criados depois desta chamada pertencem a esta cena
def F(c, p, key=None, off=0.0): return at(c, p, key, off)
E = 0.08
exec(open('/home/claude/longos2/plano_spec_h.py').read())
plano(globals())
for k, sc in enumerate(SC):
    fim_k = SC[k + 1][5] if k + 1 < len(SC) else len(html)
    sc[3] += html[sc[5]:fim_k]
SOLTOS = html[:SC[0][5]] if SC else html
SC = [sc[:5] for sc in SC]

# monta cenas: cada uma até a próxima (+0,25 s de sobreposição)
SC.sort(key=lambda s: s[0])
parts = []
for k, (t0, ent, fundo, extras, cor) in enumerate(SC):
    t1 = SC[k + 1][0] if k + 1 < len(SC) else DUR
    a = max(0, t0); b = min(DUR, t1 + (0.25 if k + 1 < len(SC) else 0))
    sid = f's{k}'; ex = ''
    if ent == 'cor':
        ex = f'<div id="{sid}c" class="full" style="background:{cor};z-index:40"></div>'
        js.append(f'tl.fromTo("#{sid}c",{{x:0}},{{x:-2000,duration:0.28,ease:"power2.inOut"}},{r3(a)});'); sfx(a, 'whip')
    elif ent == 'flash':
        ex = f'<div id="{sid}f" class="full" style="background:#fff;opacity:0;z-index:40"></div>'
        js.append(f'tl.fromTo("#{sid}f",{{opacity:0.5}},{{opacity:0,duration:0.14,ease:"power2.out"}},{r3(a)});')
        js.append(f'tl.fromTo("#{sid}w",{{scale:1.15}},{{scale:1,duration:0.32,ease:"expo.out"}},{r3(a)});'); sfx(a, 'boom', 0.5)
    elif ent == 'whip':
        js.append(f'tl.fromTo("#{sid}w",{{x:1900,filter:"blur(20px)"}},{{x:0,filter:"blur(0px)",duration:0.28,ease:"expo.out"}},{r3(a)});'); sfx(a, 'whoosh')
    elif ent == 'iris':
        js.append(f'tl.fromTo("#{sid}w",{{clipPath:"circle(0% at 50% 50%)"}},{{clipPath:"circle(75% at 50% 50%)",duration:0.4,ease:"power2.inOut"}},{r3(a)});'); sfx(a, 'whoosh', 0.7)
    elif ent == 'up':
        js.append(f'tl.fromTo("#{sid}w",{{y:1080,filter:"blur(14px)"}},{{y:0,filter:"blur(0px)",duration:0.32,ease:"expo.out"}},{r3(a)});'); sfx(a, 'whoosh', 0.8)
    elif ent == 'glitch':
        js.append(f'tl.fromTo("#{sid}w",{{x:0}},{{keyframes:{{x:[40,-30,22,-12,0],filter:["hue-rotate(90deg)","hue-rotate(-60deg)","hue-rotate(40deg)","none","none"]}},duration:0.22,ease:"none"}},{r3(a)});'); sfx(a, 'glitch', 0.7)
    parts.append(f'<div id="{sid}" class="clip" data-start="{r3(a)}" data-duration="{r3(b - a)}" data-track-index="{1 + k % 2}" style="position:absolute;inset:0;z-index:{k + 1};overflow:hidden">'
                 f'<div id="{sid}w" class="full">{fundo}{"".join(extras)}</div>{ex}</div>')

# ---------------- legenda ----------------
UN = ['zero','um','dois','três','quatro','cinco','seis','sete','oito','nove','dez','onze','doze','treze','catorze','quinze','dezesseis','dezessete','dezoito','dezenove']
DZ = {'vinte':20,'trinta':30,'quarenta':40,'cinquenta':50,'sessenta':60,'setenta':70,'oitenta':80,'noventa':90}
MERGE = []
for y in range(1960, 2031):
    if y < 2000:
        base = ['mil', 'novecentos', 'e']; r = y - 1900
    else:
        base = ['dois', 'mil', 'e']; r = y - 2000
    if r < 20: tail = [UN[r]]
    else:
        d = [k for k, v in DZ.items() if v == r // 10 * 10][0]; tail = [d] + (['e', UN[r % 10]] if r % 10 else [])
    if y == 2000: MERGE.append((['dois', 'mil'], '2000')); continue
    MERGE.append((base + tail, str(y)))
MERGE.sort(key=lambda x: -len(x[0]))
if os.path.exists(f'{H}/merge.json'): MERGE = [(a.split(), b) for a, b in json.load(open(f'{H}/merge.json'))] + MERGE
KEYS = set(json.load(open(f'{H}/keys.json'))) if os.path.exists(f'{H}/keys.json') else set()
grupos = []
for x in P:
    ws = x['words']; toks = []; j = 0
    while j < len(ws):
        hit = None
        for seq, rep in MERGE:
            n = len(seq)
            if [limpa(w['w']) for w in ws[j:j + n]] == seq:
                hit = (n, rep + re.sub(r'[\wÀ-ÿ-]', '', ws[j + n - 1]['w'])); break
        if hit:
            toks.append({'w': hit[1], 'ini': ws[j]['ini']}); j += hit[0]
        else:
            toks.append(dict(ws[j])); j += 1
    g = []
    for t_ in toks:
        t_['key'] = limpa(t_['w']) in KEYS or t_['w'].strip('.,?!:') in KEYS
        g.append(t_)
        if len(g) >= 5 or sum(len(u['w']) for u in g) >= 26 or re.search(r'[,.:?!]$', t_['w']):
            grupos.append(g); g = []
    if g: grupos.append(g)
caps = []
for k, g in enumerate(grupos):
    ini = g[0]['ini'] - 0.04
    fim = (grupos[k + 1][0]['ini'] - 0.04) if k + 1 < len(grupos) else g[-1]['ini'] + 1.2
    fim = min(fim, g[-1]['ini'] + 1.3)
    gid = f'cap{k}'; spans = []
    for w_i, w in enumerate(g):
        wid = f'{gid}w{w_i}'
        txt = w['w'].rstrip('.,:;') if w['key'] else w['w']
        sty = f'background:{ROSA};padding:0 12px' if w['key'] else ''
        spans.append(f'<span id="{wid}" class="cw" style="{sty}">{txt}</span>')
        js.append(f'tl.fromTo("#{wid}",{{opacity:0,scale:0.6,y:20}},{{opacity:1,scale:1,y:0,duration:0.22,ease:"back.out(2.2)"}},{r3(w["ini"])});')
    caps.append(f'<div id="{gid}" class="clip capg" data-start="{r3(max(0.1, ini))}" data-duration="{r3(fim - max(0.1, ini) + 0.02)}" data-track-index="5">{"".join(spans)}</div>')

# selo do capítulo no topo
chap = []
for c in sorted(set(x['cap'] for x in P)):
    x0 = par(c, 0); xs = [x for x in P if x['cap'] == c]
    a = max(0.1, x0['ini'] - 0.3); b = xs[-1]['fim']
    chap.append(f'<div class="clip chip" data-start="{r3(a)}" data-duration="{r3(b - a)}" data-track-index="6">{x0["capn"].upper()}</div>')

grain = f'tl.fromTo("#grain",{{backgroundPosition:"0px 0px"}},{{backgroundPosition:"5120px 3584px",duration:{r3(DUR)},ease:"steps({int(DUR*30)})"}},0);'
doc = f'''<!doctype html>
<html><head><meta charset="utf-8">
<style>
@font-face{{font-family:RVAnton;src:url('assets/fonts/Anton-Regular.ttf')}}
@font-face{{font-family:RVMont;src:url('assets/fonts/Montserrat-VF.ttf');font-weight:100 900}}
@font-face{{font-family:RVMono;src:url('assets/fonts/SpaceMono-Bold.ttf');font-weight:400}}
@font-face{{font-family:RVMono;src:url('assets/fonts/SpaceMono-Bold.ttf');font-weight:700}}
html,body{{margin:0;background:{PRETO}}}
#root{{position:relative;width:1920px;height:1080px;overflow:hidden;background:{PRETO}}}
.abs{{position:absolute}}
.full{{position:absolute;left:0;top:0;width:1920px;height:1080px}}
.dot{{position:absolute;width:12px;height:12px;border-radius:50%;background:#fff}}
.capg{{position:absolute;left:210px;width:1500px;top:850px;height:100px;display:flex;flex-wrap:wrap;justify-content:center;align-content:flex-end;gap:4px 14px;z-index:60;overflow:visible}}
.cw{{display:inline-block;font-family:RVMont;font-weight:900;font-size:52px;line-height:1.1;color:#fff;opacity:0;text-shadow:0 5px 0 rgba(0,0,0,.6),0 0 22px rgba(0,0,0,.7)}}
.chip{{position:absolute;left:120px;top:100px;font-family:RVMono;font-weight:700;font-size:24px;color:#fff;letter-spacing:3px;z-index:61;background:rgba(11,9,16,.55);padding:6px 14px;border-left:6px solid {ROSA}}}
#grain{{position:absolute;inset:0;background-image:url('assets/grain.png');mix-blend-mode:overlay;opacity:.5;z-index:50}}
#vig{{position:absolute;inset:0;background:radial-gradient(ellipse at 50% 50%,transparent 60%,rgba(0,0,0,.5) 100%);z-index:51}}
#marca{{position:absolute;right:120px;top:100px;font-family:RVMono;font-weight:700;font-size:24px;color:#fff;letter-spacing:3px;z-index:62}}
</style>
<script src="assets/gsap.min.js"></script>
</head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{r3(DUR)}" data-width="1920" data-height="1080">
{chr(10).join(parts)}
<div id="grain" class="clip" data-start="0" data-duration="{r3(DUR)}" data-track-index="3"></div>
<div id="vig" class="clip" data-start="0" data-duration="{r3(DUR)}" data-track-index="4"></div>
<div id="marca" class="clip" data-start="0" data-duration="{r3(DUR)}" data-track-index="7">RAPVOZ <span style="color:{ROSA}">●</span> DOC</div>
{chr(10).join(chap)}
{chr(10).join(caps)}
</div>
<script>
window.__timelines = window.__timelines || {{}};
const fmt_int = v => String(Math.round(v));
const fmt_mil = v => Math.round(v).toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g, ".");
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
{grain}
window.__timelines["main"] = tl;
</script>
</body></html>
'''
open(f'{H}/hf/index.html', 'w').write(doc)
json.dump(sorted(cues), open(f'{H}/cues.json', 'w'))
print('ok', len(SC), 'cenas', len(js), 'tweens', len(cues), 'efeitos', round(DUR, 1), 's')
