#!/bin/bash
set -eu
export ORI_RISE_PERCENT=80
mkdir -p watch/prototype-D
for mode in framesD internalD; do
  blender -b -t 8 --python-exit-code 1 -P design/studio.py -- film "$mode"
  dest=lift
  if [ "$mode" = internalD ]; then dest=linkage; fi
  ffmpeg -loglevel error -y -framerate 30 -start_number 1 -i "build/$mode/%04d.png" -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart "watch/prototype-D/$dest-D.mp4"
done
