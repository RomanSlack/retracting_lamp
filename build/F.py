from pathlib import Path
d=Path('design')
s=Path('rev-E2/design/model.py').read_text().replace('case_ash','case_cherry').replace("'ash'","'cherry'")
s=s.replace("def carvings():","def pattern_points():").replace('    cutters=[]\n','').replace('size=(.8','size=.94*(.8').replace('tilt=.96*','tilt=.94*.96*')
s=s[:s.index('            pts=')]+'''            points=[(x-7.55*size,z-tilt),(x,z+4.35*size),(x+7.55*size,z+tilt),(x,z-4.35*size)]
            yield points,(x+.75,z+.4),1.36*size
def carvings():
    cutters=[]
    for points,(cx,cz),depth in pattern_points():
        # Project beyond the blank so the cut at the face matches the paper pattern.
        k=1+.02/depth
        rim=cq.Wire.makePolygon([(cx+k*(x-cx),-62.02,cz+k*(z-cz)) for x,z in points],close=True)
        tip=cq.Vertex.makeVertex(cx,-62+depth,cz)
        cutters.append(cq.occ_impl.shapes.loft([rim,tip],cap=True,ruled=True))
    return cutters
def shoulder():
    b=post(4,1.4,3.4,0,0).fuse(post(2.5,3.4,5,0,0))
    return b.cut(post(1.6,1,6,0,0)).cut(cq.Solid.makeCone(3.25,1.6,1.65,(0,0,1.4)))

''' +s[s.index('def case():'):]
s=s.replace('308,112.4,58,0,0,0,6','308,112.8,58,0,0,0,12').replace('112,112,16,0,0,54,5','112.6,112.6,16,0,0,54,5.3').replace('338,116,3','338,114,3')
s=s.replace("""        for y in (-34,34):
            plate=plate.cut(post(1.75,1,6,x,y)).cut(cq.Solid.makeCone(3.4,1.75,1.65,(x,y,2)))
            shell=shell.cut(post(1.05,4,16,x,y))""","""        plate=plate.cut(post(1.75,1,6,x,0)).cut(cq.Solid.makeCone(3.4,1.75,1.65,(x,0,2)))
        for y in (-34,0,34):
            shell=shell.cut(post(1.05,4,16,x,y))
            if y:
                for length,width,z in [(7.6,5.6,6),(11,8.8,3.5)]:
                    plate=plate.cut(cq.Workplane('XY',origin=(x,y,1)).slot2D(length,width,90).extrude(z-1))
    cq.exporters.export(shell,str(cad/'parts'/'case_before_carving.step'))""")
s=s.replace("    cap=blank.intersect(box(112,112,4,0,0,60))","    cap=blank.intersect(box(112,112,5,0,0,60)).cut(post(3.05,64.9,67,0,0))").replace('post(1.1,59,65','post(1.1,59,66').replace('(x,y,62.9)','(x,y,63.9)').replace('112,112,2,0,0,64','112,112,1,0,0,65')
s=s.replace('flat(x,29*side,64,2,8,False)','flat(x,29*side,65,2,10,False)').replace('54.5 if top','53.5 if top')
s=s.replace("""        for y in (-34,34):
            add(f'case_woodfix_{side}_{y}','steel',cq.Solid.makeCone(3,1.03,1.97,(161*side,y,2)).fuse(post(1.03,3.97,14,161*side,y)))""","""        for y in (-34,0,34):
            if y:add(f'case_shoulder_{side}_{y}','gold',shoulder().translate((161*side,y,0)))
            z=1.4 if y else 2
            add(f'case_woodfix_{side}_{y}','steel',cq.Solid.makeCone(3,1.03,1.97,(161*side,y,z)).fuse(post(1.03,z+1.97,z+12,161*side,y)))""")
s=s.replace("def save():","def save():\n    cq.exporters.export(shoulder(),str(cad/'parts'/'case_shoulder.step'))")
(d/'model.py').write_text(s)
s=Path('rev-E2/design/shop.py').read_text().replace('Rev E','Rev F').replace("4 stable birch ply or equivalent, finished 110 square","4 birch ply plus 1 matching back veneer. Finished 110 square and 5 thick")
s=s.replace("(12,'Rail and switch screws','M2 × 8 flat head 90 degrees, max Ø4.0. Six base, four top, two switch bracket',''),","""(8,'Rail and switch screws','M2 × 8 flat head 90 degrees, max Ø4.0. Six base and two switch bracket',''),
        (4,'Top rail screws','M2 × 10 flat head 90 degrees, max Ø4.0',''),
        (4,'Shoulder bushings','Turn brass. Ø8 flange 2 high, Ø5 shoulder 1.60 high, bore Ø3.20 with 90° countersink to Ø6.50','case_shoulder'),""")
s=s.replace("Ash blank 360 × 124 × 64 finished. Machine from below','case_ash","Quartersawn American black cherry. 360 × 124 × 64 finished. Pocket from below. Hand carve after dry fit','case_before_carving").replace("2 mm ash, match grain. Install after mechanism tuning","1 mm black cherry. Match grain and balance with back veneer under ply").replace("4,'Tray to shell'","6,'Tray to shell'").replace('ash glue','veneer glue')
s=s.replace("for x in (-161,161) for y in (-34,34)","for x in (-161,161) for y in (0,)").replace('    assert len(drilling)==28',"""    assert len(drilling)==26
    table('tray-slots',['X','Y','through width','through length Y','underside recess width','recess length Y','recess depth'],[(x,y,5.6,7.6,8.8,11,1.5) for x in (-161,161) for y in (-34,34)])""")
(d/'shop.py').write_text(s)
for name in ['motion.py','check.py','viewer.html','studio.py','room.py','film.sh']:
 s=Path('rev-E2/design',name).read_text().replace('Rev E','Rev F').replace('Rev C','Rev F').replace('case_ash','case_cherry').replace("'ash'","'cherry'").replace('Carved ash','Carved cherry').replace('prototype-D','prototype-F').replace('internalD','internalF').replace('framesD','framesF').replace('-D.png','-F.png').replace('-D.mp4','-F.mp4').replace('((39+p*2.96)/6)**2)+.075','((39+p*2.96)/5)**2)+.125').replace('anim80','animF').replace('build/room','build/roomF')
 s=s.replace("open('build/parts100.json' if RISE_PERCENT==100 else 'build/parts.json')","open('build/parts.json')")
 (d/name).write_text(s)
