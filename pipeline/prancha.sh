#!/bin/bash
# uso: prancha.sh saida.jpg vid1 vid2 ...  (3 quadros por vídeo: 1s, 25s, 55s)
out=$1; shift; d=$(mktemp -d)
for v in "$@"; do for t in 1 25 55; do ffmpeg -v error -y -ss $t -i /home/claude/rv/out/$v/$v.mp4 -frames:v 1 -vf scale=216:384 $d/${v}_$t.png; done; done
python3 - "$d" "$out" "$@" <<'PY'
import sys
from PIL import Image,ImageDraw
d,out,vs=sys.argv[1],sys.argv[2],sys.argv[3:]
W,H=216,384;cols=len(vs);im=Image.new('RGB',(W*cols,H*3+20),'white');dr=ImageDraw.Draw(im)
for i,v in enumerate(vs):
    dr.text((i*W+4,2),v.replace('rv_',''),fill='black')
    for j,t in enumerate([1,25,55]):
        try: im.paste(Image.open(f'{d}/{v}_{t}.png'),(i*W,20+j*H))
        except Exception: pass
im.save(out,quality=78)
PY
rm -rf $d
