#!/bin/bash
# uso: monta_yt.sh <yt_id>  -> narra (se preciso), batida, mixagem, render 16:9 e miniatura
cd /home/claude/rv; v=$1; o=out_yt/$v; R=roteiros_yt/$v.json; mkdir -p $o
H=$(python3 -c "import json,hashlib;r=json.load(open('$R'));print(hashlib.md5(json.dumps([c['tts'] for c in r['cenas']]).encode()).hexdigest())")
if [ ! -f $o/narracao.wav ] || [ "$(cat $o/tts.md5 2>/dev/null)" != "$H" ]; then python3 narracao.py $R $o/narracao >$o/narra.log 2>&1 || { echo "$v ERRO narracao"; exit 1; }; echo $H > $o/tts.md5; fi
q=$(python3 -c "import json;print(json.load(open('$R'))['quadro'])")
read D TH < <(python3 - <<PY
import json;t=json.load(open('$o/narracao_tempos.json'));r=json.load(open('$R'));f=t['cenas'][0]['frases'][0]['fim']
print(round(t['duracao']+float(r.get('outro',12))+0.5,2), round(min(4.0,max(1.8,f)),2))
PY
)
python3 beat.py $q $D $TH $o/beat.wav >/dev/null
ffmpeg -y -loglevel error -i $o/narracao.wav -i $o/beat.wav -filter_complex \
"[0:a]aresample=48000,asplit=2[v1][v2];[1:a]volume=0.12[b];[b][v2]sidechaincompress=threshold=0.02:ratio=5:attack=15:release=350[bd];[v1][bd]amix=inputs=2:duration=longest:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11" \
-ar 48000 $o/mix.wav || { echo "$v ERRO mix"; exit 1; }
python3 render_yt.py $R $o/narracao_tempos.json $o/$v "" $o/mix.wav > $o/render.log 2>&1 || { echo "$v ERRO render"; exit 1; }
python3 miniatura.py $R $o/miniatura.jpg >/dev/null && echo "$v ok $D s"
rm -f $o/beat.wav $o/mix.wav $o/narracao_raw.wav
