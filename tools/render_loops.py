"""Render the three views for the README. Run from the repository root."""
import os, sys
from pathlib import Path
shot = sys.argv[-1]
root = Path.cwd()
out = root / 'tmp' / 'animation' / shot
out.mkdir(parents=True, exist_ok=True)
os.environ['ORI_RISE_PERCENT'] = '80'
if shot == 'scissor':
    os.chdir(root / 'archive')
    exec(Path('design/studio.py').read_text().split("if mode=='table':")[0])
    studio('mechanism')
    os.chdir(root)
else:
    exec(Path('tools/artist.py').read_text().split('s.render.resolution_x=')[0])
    b.data.objects.remove(coil,do_unlink=True)
    b.data.objects.remove(cover,do_unlink=True)
    if shot == 'table':
        exec(Path('archive/design/room.py').read_text().split("if 'movie' in args:")[0])
        aim(cam,(290,-1200,460),(0,0,140))
        cam.data.lens=59
        cam.data.dof.focus_distance=(cam.location-v((0,-38,145))).length
        cam.data.dof.aperture_fstop=.7
    else:
        objects['case'].hide_render=True
if shot == 'table':
    s.render.resolution_x, s.render.resolution_y = 1056,550
    s.cycles.samples=36
else:
    key.energy,rim.energy,fill.energy=570,315,120
    aim(cam,(255,-1000,415),(0,0,145))
    cam.data.type='ORTHO'
    cam.data.ortho_scale=3.93
    s.render.resolution_x,s.render.resolution_y=640,640
    s.cycles.samples=24
s.render.use_persistent_data=True
s.cycles.denoiser='OPTIX'
s.render.image_settings.file_format='PNG'
s.render.image_settings.compression=15
# Render each position once. Both lifts share the same illustrative cap trajectory.
for idx in [0,54,27]+[i for i in range(1,54) if i!=27]:
    target=out/f'{idx:03}.png'
    if target.exists():continue
    t=idx/54
    lift=236.8*(1-math.cos(math.pi*t))/2
    if shot=='scissor':
        frame(lift)
    else:
        wire=place(lift)
        if shot=='table':
            shade=hood(lift)
            glow.default_value=3.7*min(1,max(0,(lift-1.8)/14))
    s.render.filepath=str(target)
    b.ops.render.render(write_still=True)
    if shot!='scissor':
        b.data.objects.remove(wire,do_unlink=True)
        if shot=='table':b.data.objects.remove(shade,do_unlink=True)
