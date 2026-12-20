from pathlib import Path
p=Path('design/studio.py')
s=p.read_text().replace('    o=objects[name]=mesh(name,verts,faces,mats[mat])','''    if name=='fixedeye_spring_space':
        # Illustrative coil pitch only. The STEP specifies the swept envelope.
        verts=[];faces=[]
        for j in range(721):
            f=j/720
            ang=2*pi*24*f
            radial=min(1,24*f,24*(1-f))
            for i in range(10):
                a=2*pi*i/10
                radius=6*radial+.72*cos(a)
                verts.append((9+f*(actuator(0)[2]-18)+.72*sin(a),-9+radius*cos(ang),radius*sin(ang)))
                if j:
                    q=(j-1)*10
                    faces.append((q+i,q+10+i,q+10+(i+1)%10,q+(i+1)%10))
    o=objects[name]=mesh(name,verts,faces,mats[mat])''').replace('and \'case\' not in name:',"and 'case' not in name and name!='fixedeye_spring_space':").replace("('inside' if inside else 'frames')","('internalC' if inside else 'frames')").replace("if not inside:b.ops.wm.save_as_mainfile","if not inside:b.ops.wm.save_as_mainfile")
p.write_text(s)
p=Path('design/film.sh')
s=p.read_text().replace('frames inside','frames internalC').replace('= inside','= internalC')
p.write_text(s)
p=Path('design/studio.py');p.write_text(p.read_text().replace("inside='inside' in args","inside='internalC' in args"))
