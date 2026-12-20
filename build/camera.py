from pathlib import Path
file=Path('design/studio.py')
s=file.read_text().replace('(-124,65,15)','(-124,75,15)').replace('328,-750,331),(0,0,52),69','390,-878,490),(0,0,160),74').replace('336,-686,425),(0,0,26),71','336,-730,468),(0,0,32),71').replace('156,-280,250),(5,0,49),70','193,-338,290),(5,0,62),70').replace('213,-544,231),(0,0,62),52','294,-912,375),(0,0,168),74').replace('-274,-784,257),(0,0,57),69','-327,-894,405),(0,0,166),74').replace('308,-732,357),(0,0,52),69','348,-895,505),(0,0,162),74').replace('else 90,','else OPEN,').replace('w*9/16','w*9/16 if name in ("closed","detail") else w').replace('frame_end=192','frame_end=300').replace('range(1,193)','range(1,301)').replace('if f<=125','if f<=213').replace('if f<=173','if f<=281').replace('f-125)/48','f-213)/68').replace('f-173)/6','f-281)/6').replace('s.frame_set(90)','s.frame_set(186)').replace('resolution_x=1440;s.render.resolution_y=810','resolution_x=1200;s.render.resolution_y=1200').replace('render(str(out),1440,12)','render(str(out),1200,10)').replace('2400,72','2160,48').replace('level*3.4','level*4.0').replace("(.4,'ffdd96'),(.72,'fbb661'),(1,'cd8036')","(.33,'ffcc81'),(.78,'d98e45'),(1,'d49254')").replace("(.017,.02,.035)","(.022,.023,.037)")
s=s.replace('    for f in range(1,301):\n        z=motion(f)','''    name='mechanism' if inside else 'film'
    for f in range(1,301):
        z=motion(f)
        k=max(0,z)/OPEN
        high=(168 if inside else 162)
        aim(cam,((294 if inside else 348),(-912 if inside else -895),(375 if inside else 505)-(high-43)*(1-k)),(0,0,43+(high-43)*k))
        cam.keyframe_insert(data_path='location',frame=f)
        cam.keyframe_insert(data_path='rotation_euler',frame=f)''')
file.write_text(s)
