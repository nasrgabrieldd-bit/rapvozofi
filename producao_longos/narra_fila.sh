#!/bin/bash
# narra cada LN que tiver roteiro.json e ainda não tiver tempos.json, em sequência
while true; do
  feito=1
  for L in L1 L2 L3 L4 L5; do
    D=/home/claude/longos2/$L
    if [ -f $D/roteiro.json ] && [ -f $D/PRONTO ] && [ ! -f $D/tempos.json ]; then
      feito=0; echo "START $L $(date +%T)" >> /home/claude/longos2/narra.log
      python3 /home/claude/longos2/narra_longo.py $D > $D/narra.log 2>&1 && echo "OK $L $(date +%T)" >> /home/claude/longos2/narra.log || { echo "FAIL $L" >> /home/claude/longos2/narra.log; touch $D/tempos.json.fail; }
    fi
  done
  [ -f /home/claude/longos2/FIM_NARRA ] && break
  sleep 30
done
