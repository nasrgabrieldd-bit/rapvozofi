#!/bin/bash
# renderiza em sequência os longos listados, cada um só depois que o anterior terminou
for L in "$@"; do
  while pgrep -f "render_longo.sh" > /dev/null; do sleep 60; done
  while [ ! -f /home/claude/longos2/$L/hf/index.html.ok ]; do sleep 60; done
  /home/claude/longos2/render_longo.sh $L
done
