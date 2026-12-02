#!/bin/bash
# uso: fila_yt.sh yt_a yt_b ...  (sequencial)
cd /home/claude/rv
for v in "$@"; do ./monta_yt.sh $v >> out_yt/fila.log 2>&1; done
echo "FIM $(date +%T)" >> out_yt/fila.log
