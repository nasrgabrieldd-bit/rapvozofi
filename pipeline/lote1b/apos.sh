#!/bin/bash
# uso: apos.sh <pid> vids...  -> espera o pid terminar e roda a fila
cd /home/claude/rv; p=$1; shift
while kill -0 $p 2>/dev/null; do sleep 15; done
./lote1b/fila.sh "$@"
