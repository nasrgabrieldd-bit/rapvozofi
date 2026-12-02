#!/bin/bash
cd /home/claude/rv
if ! pgrep -f "worker_yt.sh" >/dev/null; then
  # limpa render parcial do item em andamento (sem miniatura = incompleto)
  setsid nohup ./worker_yt.sh > /dev/null 2>&1 < /dev/null &
  echo "worker reiniciado $(date +%T)"
else echo "worker ok"; fi
grep -vxF -f out_yt/feitos.txt out_yt/pendentes.txt | wc -l
