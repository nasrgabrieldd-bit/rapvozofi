"""Seção '## Pronúncia (TTS)' do roteiro -> LN/tts.json. uso: python3 pron2tts.py LN_v2.md LN/tts.json"""
import re, json, sys
md = open(sys.argv[1]).read()
m = re.search(r'^## Pronúncia[^\n]*\n(.*?)(?=^## )', md, re.S | re.M)
out = {}
for line in (m.group(1) if m else '').splitlines():
    line = line.strip()
    if line.startswith('|'):
        cells = [c.strip() for c in line.strip('|').split('|')]
        if len(cells) >= 2 and not set(cells[0]) <= set('-: ') and cells[0].lower() not in ('escrito', 'texto', 'palavra'):
            line = cells[0] + ' → ' + ' / '.join('"' + x.strip() + '"' for x in cells[1].split('/'))
        else:
            continue
    line = line.lstrip('-* ').strip()
    for item in re.split(r'\s+·\s+', line):
        if '→' not in item: continue
        a, b = item.split('→', 1)
        a_ks = [x.strip().strip('"“”') for x in a.split('/')]
        b_vs = [x.strip().strip('"“”') for x in re.findall(r'["“]([^"”]+)["”]', b)] or [b.strip()]
        for i, k in enumerate(a_ks):
            v0 = b_vs[min(i, len(b_vs) - 1)]
            v = v0.replace('-', ' ') if re.fullmatch(r'[A-Z0-9 ]{2,6}', k) else v0.replace('-', '')
            v = re.sub(r'\s*\(.*?\)', '', v).strip()
            if k and v and k != v: out[k] = v
json.dump(out, open(sys.argv[2], 'w'), ensure_ascii=False, indent=1)
print(len(out), 'entradas'); [print(' ', k, '→', v) for k, v in list(out.items())[:40]]
