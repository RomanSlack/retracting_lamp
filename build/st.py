from pathlib import Path
p=Path('design/studio.py')
s=p.read_text().replace("if f and name.startswith(('arm','head','pin','cross')):",'''if name=='fixedeye_spring_space':
            k=(actuator(lift)[2]-18)/(actuator(0)[2]-18)
            o.scale.x=k
            o.location+=o.rotation_euler.to_matrix() @ v((9*(1-k),0,0))
            if f:o.keyframe_insert(data_path='scale',frame=f)
        if f and name.startswith(('arm','head','pin','cross','crank','moving','fixedeye')):''').replace("inside=name=='mechanism'","inside=name in ('mechanism','drive')").replace("    'open':((390,-878,490),(0,0,160),74),","""    'front':((0,-1000,182),(0,0,182),74),
    'drive':((-99,-440,320),(-37,0,36),71),
    'open':((250,-970,486),(0,0,164),76),""").replace("    frame(0 if name in", """    cam.data.type='ORTHO' if name=='front' else 'PERSP'
    if name=='front':
        cam.data.ortho_scale=4.24
        lead.hide_render=True
        objects['Ground'].hide_render=True if 'Ground' in objects else False
    if name=='drive':objects['base_ring'].hide_render=True
    b.data.objects['Ground'].hide_render=name=='front'
    if name=='front':s.world.color=(.16,.15,.13)
    frame(0 if name in""").replace("        objects['Ground'].hide_render=True if 'Ground' in objects else False\n",'').replace("('closed','detail','mechanism')","('closed','detail','mechanism','drive')").replace('("closed","detail")','("closed","detail","drive")').replace("['open','closed','mechanism','detail','dusk']","['front','drive','open','closed','mechanism','dusk']").replace("render('watch/'+name+'.png',2160,48)","render('watch/rev-C/'+name+'-C.png',1920,36)").replace("s.frame_set(186)","s.frame_set(185)").replace("else ease((z-9)/21)","else ease((z-4)/12)")
p.write_text(s)
p=Path('design/film.sh')
p.write_text(p.read_text().replace('watch/$dest.mp4','watch/rev-C/$dest-C.mp4'))
