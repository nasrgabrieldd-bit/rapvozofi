#!/bin/bash
cd /home/claude/rv
for v in "$@"; do
 cp out/$v/narracao.wav out/$v/$v.wav; python3 render2.py roteiros/$v.json out/$v/narracao_tempos.json /home/claude/entrega3 out/$v/$v > out/$v/render.log 2>&1 && echo "$v ok" || echo "$v ERRO"
done
echo FIM
