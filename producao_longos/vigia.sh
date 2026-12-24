#!/bin/bash
# se a máquina reiniciou e matou a fila, religa (o render pula pedaços prontos)
cd /home/claude/longos2
if ! pgrep -f "render_longo.sh" >/dev/null && ! pgrep -f "fila_render.sh" >/dev/null; then
  pend=""
  for L in L4 L1 L2 L5; do grep -q FINAL $L/out/render.log 2>/dev/null || pend="$pend $L"; done
  if [ -n "$pend" ]; then
    for L in $pend; do rm -rf $L/out/work-* $L/out/.p*-transaction-* 2>/dev/null; done
    nohup setsid ./fila_render.sh $pend > /dev/null 2>&1 < /dev/null &
    echo "religado:$pend $(date +%T)" >> vigia.log
  fi
fi
for L in L4 L1 L2 L5; do echo "$L $(tail -1 $L/out/render.log 2>/dev/null)"; done
