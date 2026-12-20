"""Render the G assembly in the tabletop scene. Run from the project root."""
from pathlib import Path
import sys
sys.argv.extend(['--','readme'])
exec(Path('tools/artist.py').read_text().split('s.render.resolution_x=')[0])
exec(Path('archive/design/room.py').read_text().split("if 'movie' in args:")[0])
s.render.resolution_x=1920
s.render.resolution_y=1000
s.cycles.samples=72
s.render.image_settings.quality=95
aim(cam,(290,-1200,460),(0,0,140))
cam.data.lens=59
cam.data.dof.focus_distance=(cam.location-v((0,-38,145))).length
cam.data.dof.aperture_fstop=.7
for shot in ['table','closed']:
    target=Path('watch/prototype-G',f'ori-g-{shot}.jpg')
    if shot=='closed':
        b.data.objects.remove(cover,do_unlink=True)
        b.data.objects.remove(coil,do_unlink=True)
        hood(0)
        place(0)
        glow.default_value=0
        aim(cam,(304,-765,433),(0,-3,42))
        cam.data.lens=62
        cam.data.dof.focus_distance=(cam.location-v((0,-25,52))).length
        cam.data.dof.aperture_fstop=1.1
    if target.exists():continue
    s.render.filepath=str(target.resolve())
    b.ops.render.render(write_still=True)
