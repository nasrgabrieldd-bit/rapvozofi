#!/bin/bash
# render de um longo em pedaços de 180 s, depois junta e mixa. uso: render_longo.sh LN
L=$1; D=/home/claude/longos2/$L; cd $D/hf
export HYPERFRAMES_NO_TELEMETRY=1 DO_NOT_TRACK=1 PUPPETEER_EXECUTABLE_PATH=/usr/bin/google-chrome
DUR=$(python3 -c "import json;print(json.load(open('$D/tempos.json'))['duracao'])")
N=$(python3 -c "import math;print(math.ceil($DUR/180))")
: > $D/out/lista.txt
for i in $(seq 0 $((N-1))); do
  S=$((i*180)); E=$(python3 -c "print(min($DUR,($i+1)*180))")
  P=$D/out/p$i.mp4
  if [ ! -s $P ]; then
    rm -rf /root/.cache/hyperframes/history/* 2>/dev/null
    npx -y hyperframes render -c index.html -o $P --crf 20 --workers 1 --quiet --video-frame-format jpg --sdr --start $S --end $E . > $D/out/p$i.log 2>&1 || { echo "FALHOU p$i $(date +%T)" >> $D/out/render.log; exit 1; }
  fi
  echo "ok p$i $(date +%T)" >> $D/out/render.log
  echo "file '$P'" >> $D/out/lista.txt
done
LONG_DIR=$D python3 /home/claude/longos2/mix_longh.py $D/out/lista.txt $D/out/${L}_final.mp4 >> $D/out/render.log 2>&1 && echo "FINAL $(date +%T)" >> $D/out/render.log
