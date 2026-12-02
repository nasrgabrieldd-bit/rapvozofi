while ! grep -q FIM narra.log; do sleep 10; done
for v in rv_mulheres_001 rv_quebrada_001; do python3 narracao.py roteiros/$v.json out/$v/narracao | tail -1 | sed "s/^/$v /"; done
for f in roteiros/*.json; do v=$(basename $f .json); cp out/$v/narracao.wav out/$v/$v.wav
 python3 render2.py $f out/$v/narracao_tempos.json /home/claude/entrega2 out/$v/$v > out/$v/render.log 2>&1 && echo "$v ok $(ffprobe -v error -show_entries format=duration -of csv=p=0 out/$v/$v.mp4)" || echo "$v ERRO"; done
cp rv_raiz_001/narracao.wav rv_raiz_001/rv_raiz_001.wav
python3 render.py roteiro_rv_raiz_001.json rv_raiz_001/narracao_tempos.json /home/claude/entrega_codex/rv_raiz_001/rv_raiz_001/imagens rv_raiz_001/rv_raiz_001 > rv_raiz_001/render2.log 2>&1 && echo "rv_raiz_001 ok"
echo FIM
