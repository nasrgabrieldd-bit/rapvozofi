#!/bin/bash
# refaz o trecho p3 do L1 (selo SEGUE -> O SHOW SEGUE) depois que o L5 terminar
D=/home/claude/longos2
until grep -q FINAL $D/L5/out/render.log 2>/dev/null; do sleep 60; done
while pgrep -f "render_longo.sh" > /dev/null; do sleep 60; done
mv $D/L1/out/p3.mp4 $D/L1/out/p3_antigo.mp4
rm -f $D/L1/out/L1_final.mp4 $D/L1/out/entregue
echo "refaz p3 $(date +%T)" >> $D/L1/out/render.log
$D/render_longo.sh L1 && $D/entrega.sh L1 > $D/L1/out/entrega2.log 2>&1 && touch $D/L1/out/entregue2
