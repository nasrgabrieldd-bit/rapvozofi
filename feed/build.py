"""Monta o painel de aprovação: imagens finais (JPG) e itens.json com a fila planejada.

Fila: 11h = frase, 21h = foto, de 02/01/2027 21h até 05/02/2027 21h.
"""
import json, os, re, datetime as dt
from PIL import Image, ImageOps, ImageEnhance

AQUI = os.path.dirname(os.path.abspath(__file__))
SITE = os.path.join(AQUI, 'site')
os.makedirs(os.path.join(SITE, 'img'), exist_ok=True)

AVISO_FOTO = ('As imagens não são nossas. Se esta foto é sua, chama no direct '
              'que a gente te marca ou remove.')
AVISO_VIRAL = ('Frase que circula na internet sem autor conhecido. Se for sua, '
               'chama no direct que a gente dá o crédito.')


def norm(t):
    """Um parágrafo por bloco (texto, Fontes, hashtags, aviso), com linha em branco entre eles."""
    paras = []
    for bloco in re.split(r'\n\s*\n', t.strip()):
        cur = []
        for ln in bloco.split('\n'):
            ln = ln.strip()
            if not ln:
                continue
            if ln.startswith(('Fontes:', 'Fonte:', '#', 'Imagens ilustrativas')):
                if cur:
                    paras.append('\n'.join(cur)); cur = []
                paras.append(ln)
            else:
                cur.append(ln)
        if cur:
            paras.append('\n'.join(cur))
    return '\n\n'.join(paras)


def foto_final(src, dst):
    im = ImageOps.exif_transpose(Image.open(src)).convert('L')
    im = ImageOps.autocontrast(im, cutoff=1)
    im = ImageEnhance.Contrast(im).enhance(1.08)
    w, h = im.size
    r = h / w
    if r > 1.25:
        if r <= 1.45:
            nh = int(w * 1.25)
            t = (h - nh) // 2
            im = im.crop((0, t, w, t + nh))
        else:
            nw = int(h / 1.25)
            fundo = Image.new('L', (nw, h), 0)
            fundo.paste(im, ((nw - w) // 2, 0))
            im = fundo
    elif r < 1 / 1.91:
        nh = int(w / 1.91)
        fundo = Image.new('L', (w, nh), 0)
        fundo.paste(im, (0, (nh - h) // 2))
        im = fundo
    w, h = im.size
    if w != 1080:
        im = im.resize((1080, round(h * 1080 / w)), Image.LANCZOS)
    im.convert('RGB').save(dst, quality=90, optimize=True)


def main():
    frases = json.load(open(os.path.join(AQUI, 'frases/candidatas.json')))
    cur_p = os.path.join(AQUI, 'fotos/curadoria.json')
    fotos = json.load(open(cur_p)) if os.path.exists(cur_p) else []
    fotos = sorted(fotos, key=lambda f: -f.get('nota', 3))

    itens = []
    for f in frases:
        dst = f'img/{f["id"]}.jpg'
        Image.open(os.path.join(AQUI, 'frases', f['id'] + '.png')).convert('RGB').save(
            os.path.join(SITE, dst), quality=92)
        leg = norm(f['legenda'])
        if f['tipo'] == 'viral':
            leg += '\n\n' + AVISO_VIRAL
        itens.append({'id': f['id'], 'tipo': 'frase', 'img': dst, 'texto': f['texto'],
                      'origem': f['tipo'], 'fonte': f.get('ref'), 'legenda': leg})
    for f in fotos:
        fid = 'ft_' + f['id']
        dst = f'img/{fid}.jpg'
        if not os.path.exists(os.path.join(SITE, dst)):
            foto_final(os.path.join(AQUI, f['arquivo']), os.path.join(SITE, dst))
        itens.append({'id': fid, 'tipo': 'foto', 'img': dst, 'texto': f.get('frase'),
                      'nota': f.get('nota'), 'fonte': f.get('pin'),
                      'legenda': norm(f['legenda']) + '\n\n' + AVISO_FOTO})

    # fila planejada
    fr = [i for i in itens if i['tipo'] == 'frase']
    ft = [i for i in itens if i['tipo'] == 'foto']
    d, fim = dt.date(2027, 1, 2), dt.date(2027, 2, 5)
    while d <= fim:
        if d > dt.date(2027, 1, 2) and fr:
            i = fr.pop(0); i['data'] = d.isoformat(); i['hora'] = '11:00'
        if ft:
            i = ft.pop(0); i['data'] = d.isoformat(); i['hora'] = '21:00'
        d += dt.timedelta(days=1)
    json.dump(itens, open(os.path.join(SITE, 'itens.json'), 'w'), ensure_ascii=False, indent=0)
    print(len(itens), 'itens;', sum(1 for i in itens if i.get('data')), 'na fila;',
          len(fotos), 'fotos;', len(frases), 'frases')


if __name__ == '__main__':
    main()
