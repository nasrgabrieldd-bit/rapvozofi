# Monta um filme "Linha do Rap" (transit-map) a partir do molde esp_01 e do roteiro/tempos do especial.
# uso: python3 build_linha.py esp_XX "LINHA DO RAP #N" "subtítulo" "frase do bloco final" "#cor"
import json, sys, re, shutil, os
esp, titulo, sub, fimtxt, cor = sys.argv[1:6]
F = '/home/claude/ext/lemo-opuscar/films/'; R = f'/home/claude/rv/especiais/{esp}/'
dst = F + esp
if os.path.exists(dst): shutil.rmtree(dst)
os.makedirs(dst)
for f in ['film.js', 'gl.js', 'index.html', 'timeline.js']: shutil.copy(F + 'esp_01/' + f, dst)
shutil.copytree(F + 'esp_01/fonts', dst + '/fonts')
rot = json.load(open(R + 'roteiro.json')); tem = json.load(open(R + 'out/narracao_tempos.json'))
cen = [{'id': c['id'], 'ano': c['ano'], 'nome': c['nome'], 'nota': c['nota'], 'ini': round(t['ini'], 3), 'fim': round(t['fim'], 3)} for c, t in zip(rot['cenas'], tem['cenas'])]
open(dst + '/cenas.js', 'w').write('window.CENAS=' + json.dumps(cen, ensure_ascii=False) + f";window.NARR_DUR={round(tem['duracao'], 3)};")
pos = [(-18, -7), (-14, -7), (-10, -7), (-7, -3), (-3, 0), (1, 0), (5, 0), (8, -3), (8, -7), (12, -7), (16, -7), (19, -3)]
old = ['s1980', 's1984', 's1985', 's1988', 's1990', 's1997', 's1999', 's2018', 's2019', 's2023', 's2024', 's2026']
est = [c for c in rot['cenas'] if c['ano']]
ids = [c['id'] for c in est]
def tit(s): return s if not s.isupper() else s.title().replace(' E ', ' e ').replace(' Do ', ' do ').replace(' Da ', ' da ').replace(' No ', ' no ').replace(' De ', ' de ')
st = ',\n'.join(f"  {c['id']}: [{p[0]}, {p[1]}, {json.dumps(c.get('rotulo') or tit(c['nome']), ensure_ascii=False)}, {json.dumps(c['nota'], ensure_ascii=False)}, 1]" for c, p in zip(est, pos))
net = open(F + 'esp_01/net.js').read()
a = net.index('const ST = {'); b = net.index('};', a); net = net[:a] + 'const ST = {\n' + st + ',\n' + net[b:]
a = net.index('route: ['); b = net.index(']', a); net = net[:a] + 'route: [' + ', '.join(f"'{i}'" for i in ids) + net[b:]
net = net.replace("color: '#F2B705'", f"color: '{cor}'").replace('// Linha do Rap #1', f'// {titulo}')
open(dst + '/net.js', 'w').write(net)
tl = open(dst + '/timeline.js').read()
a = tl.index('const CALL = {'); b = tl.index('};', a)
calls = dict(re.findall(r"(s\d{4}): (\[[^\]]+\])", tl[a:b]))
tl = tl[:a] + 'const CALL = {\n  ' + ', '.join(f"{n}: {calls[o]}" for n, o in zip(ids, old)) + ',\n' + tl[b:]
a = tl.index('LABEL_PREF: {'); b = tl.index('}', a)
lp = dict(re.findall(r"(s\d{4}): '(\w)'", tl[a:b]))
tl = tl[:a] + 'LABEL_PREF: { ' + ', '.join(f"{n}: '{lp[o]}'" for n, o in zip(ids, old)) + ' ' + tl[b:]
tl = tl.replace("'Rap nacional · 1980 → 2026'", json.dumps(sub, ensure_ascii=False).replace('"', "'"))
tl = tl.replace("c.fillText('LINHA DO RAP', W(-21.6), W(-10.65));", f"c.fillText('{titulo}', W(-21.6), W(-10.65));")
tl = tl.replace("'12 estações · 46 anos de rap nacional'", json.dumps(fimtxt, ensure_ascii=False).replace('"', "'"))
tl = tl.replace("LINEC = '#F2B705'", f"LINEC = '{cor}'")
open(dst + '/timeline.js', 'w').write(tl)
print('ok', dst, ids)
