#!/bin/bash
# espera a fila atual terminar e roda a próxima
cd /home/claude/rv
while pgrep -f "lote1b/fila.sh" >/dev/null; do sleep 20; done
./lote1b/fila.sh "$@"
