#!/bin/bash
# processa out_yt/pendentes.txt (um id por linha), um por vez; marca feitos em out_yt/feitos.txt
cd /home/claude/rv; touch out_yt/pendentes.txt out_yt/feitos.txt
while true; do
  v=$(grep -vxF -f out_yt/feitos.txt out_yt/pendentes.txt | head -1)
  if [ -z "$v" ]; then sleep 15; continue; fi
  ./monta_yt.sh $v >> out_yt/fila.log 2>&1; echo $v >> out_yt/feitos.txt
done
