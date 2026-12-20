# Rebuilding the README animations

Run these commands from the repository root. The Blender scenes share the earlier studio, materials and room in `archive/design/`. They use the saved G mesh here and the F mesh in `archive/build/`. Both mechanisms follow the same illustrative cap motion. The 7.5 second loops include pauses at both ends.

The renders used Blender 5.3 with Cycles and OptiX, FFmpeg with drawtext, and Noto Serif Regular on Linux.

```sh
for view in table scissor sleeves; do
  blender -b --python-exit-code 1 -P tools/render_loops.py -- "$view"
done
bash tools/encode_loops.sh
```

Frames are saved as they render in `tmp/animation/<view>/`. A rerun skips existing frames. After changing geometry or the camera, move the old frame folders aside before rendering. The encoder uses fixed background masks around the moving parts, so check their edges if the framing changes. Use fresh filenames for new published GIFs and update the links in the root README.

## Other tools

- `tools/scene.py` rebuilds the G render mesh from the CadQuery model.
- `tools/readme.py` renders the tabletop stills with Blender. It skips existing files.
- `tools/make.py` embeds the parts list and typefaces in the shopping sheet.
- `tools/package.py` checks the meshes with trimesh and writes the two workshop ZIPs under `watch/downloads/`.
