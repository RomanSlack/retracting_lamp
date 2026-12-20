from pathlib import Path
p=Path('design/room.py')
s=p.read_text()
s=s[:s.index('for pct in ([')]+'''if 'movie' in args:
    import numpy as np,shutil
    duration,lifts=zip(*opening())
    s.render.image_settings.quality=96
    s.cycles.samples=14
    s.render.resolution_x=1280;s.render.resolution_y=960
    s.frame_end=240
    def ease(t):return .5-.5*cos(pi*max(0,min(t,1)))
    def position(f):
        if f<=23:return PRESS*ease((f-15)/8)
        if f<=160:return float(np.interp((f-23)/30,duration,lifts))
        if f<=220:return OPEN+(PRESS-OPEN)*ease((f-160)/60)
        return PRESS*(1-ease((f-220)/6))
    for f in range(1,241):
        k=position(f);frame(k,f,.94*ease((k-4)/12))
    s.frame_set(136)
    for screen in b.data.screens:
        for a in screen.areas:
            if a.type=='VIEW_3D':
                a.spaces.active.region_3d.view_perspective='CAMERA'
                a.spaces.active.shading.color_type='MATERIAL'
    b.ops.wm.save_as_mainfile(filepath=str(Path('cad/Ori-table.blend').resolve()),compress=True)
    still={}
    for f in range(1,241):
        path=Path('build/anim80')/f'{f:04d}.jpg'
        k=position(f)
        if not path.exists():
            if k in still:shutil.copyfile(still[k],path)
            else:
                s.frame_set(f)
                s.render.filepath=str(path.resolve())
                b.ops.render.render(write_still=True)
        still[k]=path
else:
'''+''.join('    '+i+'\n' for i in s[s.index('for pct in (['):].splitlines())
p.write_text(s)
