"""Seção '## Buscas de banco' -> LN/bq.json [[id, busca]] (clipe = vid:lg_LN_k)"""
import re, json, sys
md = open(sys.argv[1]).read(); L = sys.argv[2]
m = re.search(r'^## Buscas de banco[^\n]*\n(.*?)(?=^## |\Z)', md, re.S | re.M)
out = []
for line in m.group(1).splitlines():
    mm = re.match(r'\s*(?:\d+[.)]|[-*])\s+(.*)', line)
    if not mm: continue
    q = re.sub(r'~~.*?~~', '', mm.group(1))
    q = re.sub(r'\(.*?\)', '', q).replace('`', '').strip(' —-:*')
    q = re.split(r'\s+[—→]\s+', q)[0].strip()
    if q: out.append([f'{L}_{len(out)+1}', q])
json.dump(out, open(f'/home/claude/longos2/{L}/bq.json', 'w'), ensure_ascii=False, indent=0)
print(L, len(out)); [print(' ', x) for x in out[:4]]
