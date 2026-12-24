"""Descrição do YouTube do longo: python3 gera_desc.py LN -> desc/LN.txt (capítulos pelos tempos da narração)"""
import json, re, sys
from urllib.parse import urlparse
L = sys.argv[1]; H = '/home/claude/longos2'
md = open(f'{H}/{L}_v2.md').read(); INFO = json.load(open(f'{H}/desc/info.json'))[L]
t = json.load(open(f'{H}/{L}/tempos.json'))
UN = ['zero','um','dois','três','quatro','cinco','seis','sete','oito','nove','dez','onze','doze','treze','catorze','quinze','dezesseis','dezessete','dezoito','dezenove']
DZ = {20:'vinte',30:'trinta',40:'quarenta',50:'cinquenta',60:'sessenta',70:'setenta',80:'oitenta',90:'noventa'}
def ext(n):
    return UN[n] if n < 20 else DZ[n // 10 * 10] + ('' if n % 10 == 0 else ' e ' + UN[n % 10])
ANOS = {(('mil novecentos e ' + ext(y - 1900)) if y < 2000 else ('dois mil e ' + ext(y - 2000)) if y > 2000 else 'dois mil'): str(y) for y in range(1960, 2031)}
def dig(c):
    for k in sorted(ANOS, key=len, reverse=True): c = re.sub(r'\b' + k + r'\b', ANOS[k], c, flags=re.I)
    for n in range(31, 0, -1): c = re.sub(r'^' + ext(n) + r' de ', f'{n} de ', c, flags=re.I)
    return c
mmss = lambda s: f'{int(s)//60}:{int(s)%60:02d}'
caps = [(0 if i == 0 else p['ini'], p['capn']) for i, p in enumerate([p for p in t['pars'] if p['p'] == 0])]
fontes = re.split(r'^## Fontes[^\n]*\n', md, maxsplit=1, flags=re.M)[1]; fontes = re.split(r'^## ', fontes, maxsplit=1, flags=re.M)[0]
urls = []
for u in re.findall(r'https?://[^\s)\]>,"|]+', fontes):
    u = u.rstrip('.;'); 
    if u not in urls and 'wikipedia' not in u: urls.append(u)
dom = lambda u: urlparse(u).netloc.replace('www.', '')
out = [INFO['gancho'], '', INFO['resumo'], '', 'CAPÍTULOS'] + [f'{mmss(a)} {dig(c)}' for a, c in caps]
out += ['', 'FONTES'] + [f'{dom(u)}: {u}' for u in urls[:40]]
out += ['', ' '.join(INFO['tags'] + ['#rapvoz', '#rapnacional', '#hiphop']), '', 'Imagens ilustrativas. Não retratam as pessoas citadas no vídeo.']
txt = '\n'.join(out)
if len(txt) > 4900:
    while len(txt) > 4900: urls.pop(); txt = '\n'.join(out[:out.index('FONTES') + 1] + [f'{dom(u)}: {u}' for u in urls] + out[-4:])
open(f'{H}/desc/{L}.txt', 'w').write(txt)
print(INFO['titulo'], len(INFO['titulo'])); print('\n'.join(out[:5 + len(caps)])); print('...', len(txt), 'caracteres,', len(urls), 'fontes')
