#!/bin/bash
# processa vídeos em paralelo (2 por vez)
cd /home/claude/rv
printf "%s\n" "$@" | xargs -P 2 -I{} ./monta.sh {} >> lote1b/fila.log 2>&1
echo "FIM $(date +%H:%M)" >> lote1b/fila.log
