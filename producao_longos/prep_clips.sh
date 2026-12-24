#!/bin/bash
# clipes do Pexels -> LN/hf/assets/v/lg_LN_k.mp4 (1920x1080, 30 fps, 14 s, SDR bt709, sem áudio)
L=$1; D=/home/claude/longos2/$L/hf/assets/v; mkdir -p $D
for f in /mnt/user-data/uploads/Downloads/lg_${L}_*.mp4; do
  n=$(basename "$f" .mp4); case "$n" in *" ("*) continue;; esac
  ffmpeg -y -v error -i "$f" -t 14 -an -vf "zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30" -c:v libx264 -preset veryfast -crf 20 "$D/$n.mp4" 2>/dev/null \
  || ffmpeg -y -v error -i "$f" -t 14 -an -vf "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30,format=yuv420p" -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:v libx264 -preset veryfast -crf 20 "$D/$n.mp4"
  ffmpeg -y -v error -i $D/$n.mp4 -filter_complex "[0]split[a][b];[b]reverse[r];[a][r]concat=n=2:v=1[o]" -map "[o]" -c:v libx264 -preset veryfast -crf 20 -pix_fmt yuv420p /tmp/pp1_$L.mp4 && ffmpeg -y -v error -stream_loop -1 -i /tmp/pp1_$L.mp4 -t 24 -c:v libx264 -preset veryfast -crf 20 -g 30 -pix_fmt yuv420p /tmp/pp2_$L.mp4 && mv /tmp/pp2_$L.mp4 $D/$n.mp4
  echo "$n $(ffprobe -v error -show_entries format=duration -of csv=p=0 $D/$n.mp4)"
done
