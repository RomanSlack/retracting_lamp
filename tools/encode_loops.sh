#!/usr/bin/env bash
# Generate the two README GIFs from tools/render_loops.py frames.
set -eu
cd "$(dirname "$0")/.."
out=watch/prototype-G
frames=tmp/animation
font=/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf
# Hold the raised and folded poses. The return stroke uses the same CAD positions.
cycle="split[up][down];[down]reverse,trim=end_frame=54,setpts=PTS-STARTPTS[d];[up]trim=end_frame=54,setpts=PTS-STARTPTS[u];[d][u]concat=n=2:v=1:a=0,settb=1/100,setpts='if(eq(N,0),0,if(lte(N,54),110+N*4,210+54*4+(N-54)*6))',split[a][b];[a]palettegen[pal];[b][pal]paletteuse=dither=bayer:bayer_scale=3:diff_mode=rectangle"
encode() {
  name="$1"
  shift
  ffmpeg -hide_banner -loglevel error -filter_complex_threads 4 -y "$@" -fps_mode vfr -enc_time_base 1:100 -loop 0 -final_delay 6 "$frames/$name.gif"
  cp "$frames/$name.gif" "$out/$name.gif"
}
# Freeze the background outside the travel envelope. A feathered mask
# preserves the changing shadow near the base without encoding render noise.
freeze="format=gbrp,split=3[live][still][mask];[still]trim=end_frame=1[base];[mask]trim=end_frame=1,drawbox=color=white:t=fill"
merge="format=gbrp,boxblur=12:1[alpha];[live][base][alpha]maskedmerge"
encode ori-rise -i "$frames/table/%03d.png" \
  -filter_complex "[0:v]$freeze,drawbox=x=405:y=10:w=246:h=433:color=black:t=fill,$merge,scale=960:500:flags=lanczos,$cycle"
encode ori-lifts -i "$frames/scissor/%03d.png" -i "$frames/sleeves/%03d.png" \
  -filter_complex "[0:v][1:v]hstack,$freeze,drawbox=x=185:y=21:w=270:h=561:color=black:t=fill,drawbox=x=825:y=21:w=270:h=561:color=black:t=fill,drawbox=x=88:y=433:w=140:h=140:color=black:t=fill,$merge,scale=1000:500:flags=lanczos,pad=1000:570:0:70:color=0x1a1612,drawbox=x=499:y=0:w=2:h=570:color=0xfff6dc@0.36:t=fill,\
  drawtext=fontfile=$font:text='F':x=26:y=22:fontsize=29:fontcolor=0xe8ae78,\
  drawtext=fontfile=$font:text='G':x=526:y=22:fontsize=29:fontcolor=0xe8ae78,\
  drawtext=fontfile=$font:text='Scissor lift':x=80:y=22:fontsize=29:fontcolor=0xfff8ea,\
  drawtext=fontfile=$font:text='Nested sleeves':x=580:y=22:fontsize=29:fontcolor=0xfff8ea,\
  drawbox=x=60:y=22:w=1:h=25:color=0xba916b:t=fill,drawbox=x=560:y=22:w=1:h=25:color=0xba916b:t=fill,scale=900:513:flags=lanczos,$cycle"
