#!/bin/bash
# versão de envio 720p (< 97 MB, limite do GitHub) e push para longos/rv_longo_LN.mp4. uso: entrega.sh LN
L=$1; D=/home/claude/longos2/$L/out; F=$D/${L}_final.mp4; O=$D/rv_longo_$L.mp4
DUR=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $F)
VB=$(python3 -c "print(int((95.5e6*8/$DUR - 96e3)/1000))")
cd $D && nice -n 5 ffmpeg -y -v error -i $F -vf scale=1280:720 -c:v libx264 -preset slow -tune film -b:v ${VB}k -pass 1 -an -f mp4 /dev/null && \
nice -n 5 ffmpeg -y -v error -i $F -vf scale=1280:720 -c:v libx264 -preset slow -tune film -b:v ${VB}k -maxrate $((VB*2))k -bufsize $((VB*4))k -pass 2 -c:a aac -b:a 96k -movflags +faststart $O && rm -f ffmpeg2pass-0.log*
S=$(stat -c %s $O); echo "tamanho $S"; [ $S -lt 99000000 ] || { echo GRANDE; exit 1; }
R=/home/claude/rapvozofi; cd $R && (git update-index --no-skip-worktree longos/rv_longo_$L.mp4 2>/dev/null; true) && cp $O $R/longos/ && git add --sparse longos/rv_longo_$L.mp4 && git commit -qm "Longo $L 16:9 (720p para upload)

Co-Authored-By: Claude Opus 5.5 <noreply@anthropic.com>
Claude-Session: https://claude.ai/code/session_01XbWY4tM2C3Bod21vjmAg9P" && git fetch -q && git rebase -q origin/main && git push -q origin main && rm -f $R/longos/rv_longo_$L.mp4 && git update-index --skip-worktree longos/rv_longo_$L.mp4 && \
curl -s -o /dev/null -w "raw %{http_code}\n" -r 0-99 https://raw.githubusercontent.com/nasrgabrieldd-bit/rapvozofi/main/longos/rv_longo_$L.mp4
