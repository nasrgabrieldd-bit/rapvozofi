#!/bin/bash
# uso: monta.sh <vid> [render_only]  -> narra (se preciso), batida, mixagem e render com abertura
cd /home/claude/rv; v=$1; o=out/$v; mkdir -p $o
if [ ! -f $o/narracao.wav ] || [ roteiros/$v.json -nt $o/narracao.wav ]; then python3 narracao.py roteiros/$v.json $o/narracao >/dev/null 2>&1 || { echo "$v ERRO narracao"; exit 1; }; fi
q=$(python3 -c "import json;print(json.load(open('roteiros/$v.json'))['quadro'])")
read D TH < <(python3 - <<PY
import json;t=json.load(open('$o/narracao_tempos.json'));f=t['cenas'][0]['frases'][0]['fim']
print(round(t['duracao']+1.0,2), round(min(3.6,max(1.8,f)),2))
PY
)
python3 beat.py $q $D $TH $o/beat.wav >/dev/null
ffmpeg -y -loglevel error -i $o/narracao.wav -i $o/beat.wav -filter_complex \
"[0:a]aresample=48000,asplit=2[v1][v2];[1:a]volume=0.14[b];[b][v2]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350[bd];[v1][bd]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11" \
-ar 48000 $o/mix.wav || { echo "$v ERRO mix"; exit 1; }
python3 render3.py roteiros/$v.json $o/narracao_tempos.json /home/claude/entrega3 $o/$v "" $o/mix.wav > $o/render.log 2>&1 && echo "$v ok $D" || echo "$v ERRO render"
