#!/bin/bash
# uso: prox.sh <vid sem rv_>  -> espera render, sobe no longos-tmp e imprime payload
cd /home/claude/rv; v=rv_$1
until grep -qh "^$v " l3_fila*.log 2>/dev/null; do sleep 10; done
grep -h "^$v " l3_fila*.log | tail -1
grep -h "^$v " l3_fila*.log | tail -1 | grep -q " ok " || exit 1
./sobe_tmp.sh $v 2>&1 | tail -1
python3 lote3/payload.py $v 2>/dev/null | python3 -c "import json,sys;d=json.load(sys.stdin);print('TITLE:',d['title'],d['len']);print('PL:',d['playlist']);print('TAGS:',d['tags']);print('CONTENT:',json.dumps(d['content'],ensure_ascii=False));print('DESC:',json.dumps(d['desc'],ensure_ascii=False))"
