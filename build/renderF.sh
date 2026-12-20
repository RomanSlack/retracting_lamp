#!/bin/bash
set -eu
mkdir -p build/roomF watch/prototype-F
for mode in "stills drive mechanism front closed" "table all" "table movie"; do
 blender -b -t 8 --python-exit-code 1 -P design/studio.py -- $mode
done
.venv/bin/python design/viewer.py
cp build/roomF/80.jpg watch/prototype-F/Ori-80-F.jpg
cp build/roomF/0.jpg watch/prototype-F/Ori-closed-F.jpg
cp build/roomF/100.jpg watch/prototype-F/Ori-100-F.jpg
ffmpeg -loglevel error -framerate 30 -start_number 1 -i build/animF/%04d.jpg -c:v libx264 -crf 16 -pix_fmt yuv420p -movflags +faststart watch/prototype-F/table-F.mp4
bash design/film.sh
