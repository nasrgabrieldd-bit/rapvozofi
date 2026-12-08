#!/bin/bash
# uso: feito.sh <vid sem rv_> <post_id>  -> apaga mp4/mix (já agendado) e anota na agenda
v=$1; p=$2; d=/home/claude/rv/out/rv_$v
rm -f $d/rv_$v.mp4 $d/mix.wav $d/beat.wav
sed -i "s/| $v |/| $v ($p) |/; s/| $v$/| $v ($p)/" /home/claude/rv/lote3/agenda_l3.md
grep -c "$v ($p)" /home/claude/rv/lote3/agenda_l3.md
