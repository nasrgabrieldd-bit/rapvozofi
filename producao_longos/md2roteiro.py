"""Markdown do longo -> roteiro.json [{cap, pars, cenas}]. uso: python3 md2roteiro.py LN.md saida.json"""
import json, re, sys
md = open(sys.argv[1]).read()
narr = md.split('## Narração', 1)[1]
narr = re.split(r'\n## ', narr, 1)[0]
caps = []
for bloco in re.split(r'\n### ', narr)[1:]:
    titulo, _, corpo = bloco.partition('\n')
    titulo = re.sub(r'^\[?CAP\s*\d+\s*[·\-—:]\s*', '', titulo.strip('[] ')).strip(' ]')
    pars, cenas = [], []
    for p in [x.strip() for x in re.split(r'\n\s*\n', corpo) if x.strip()]:
        if p.startswith('#') or p.startswith('>'):
            continue
        tags = re.findall(r'\[([A-ZÁÉÍÓÚÇ]+)\s*:\s*([^\]]+)\]', p)
        txt = re.sub(r'\s*\[[^\]]*(\]|$)', '', p)          # tags e qualquer nota entre colchetes
        txt = re.sub(r'\*\*|__', '', txt)
        txt = re.sub(r'\s*\+\s*título\s*"[^"]*"', '', txt)
        txt = re.sub(r'(^|\s)\+(?=\s|$)', ' ', txt)
        txt = re.sub(r'\s{2,}', ' ', txt).strip()
        if not txt:
            continue
        pars.append(txt); cenas.append(tags)
    caps.append({'cap': titulo, 'pars': pars, 'cenas': cenas})
json.dump(caps, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
nw = sum(len(p.split()) for c in caps for p in c['pars'])
print(len(caps), 'caps', sum(len(c['pars']) for c in caps), 'pars', nw, 'palavras')
for c in caps:
    for p in c['pars']:
        if re.search(r'[\[\]+]|motion|CORTE', p):
            print('ALERTA nota no texto:', p[:120])
