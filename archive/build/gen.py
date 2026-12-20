from pathlib import Path
s=Path('build/vb.py').read_text()
s=s[:s.index('    add(\'case_tray')] + '''    for x,y,d in holes():
        plate=plate.cut(post(d/2,1,6,x,y)).cut(cq.Solid.makeCone(d-.1,d/2,d/2-.1,(x,y,2)))
    add('case_tray','steel',plate)
    contour(plate.val(),cq.Plane(origin=(0,0,4.9)),'tray_through_only')
    for x in (-145,145):
        for y in (-48,48):
            add(f'case_foot_{x}_{y}','black',post(7,0,2,x,y))
    add('case_gland','black',tube(3,54,64,-124,15).cut(tube(1.9,53,65,-124,15)))
    add('case_lead','black',tube(1.85,36,75,-124,15))
    blank=box(110,110,6,0,0,60,4.4).edges('not |Z').fillet(1.15)
    cap=blank.intersect(box(112,112,4,0,0,60))
    for y in (-29,29):
        for x in (-22,-5):
            cap=cap.cut(post(1.1,59,65,x,y)).cut(cq.Solid.makeCone(1.1,2.2,1.1,(x,y,62.9)))
    for y in (-7,7):cap=cap.cut(post(.85,59,63.6,-4,y))
    add('head_core','cap',cap)
    add('head_cap','cap',blank.intersect(box(112,112,2,0,0,64)).cut(post(3.05,64.9,67,0,0)))
    add('head_dot','gold',post(3,64.9,66,0,0))
    contour(cap.val(),cq.Plane(origin=(0,0,61)),'cap_core')
def holes():
    for side in [-1,1]:
        for x in (-23,0,23):yield x,29*side,2.2
        for x in (-48,48):yield x,40*side,3.3
        yield -4,14*side,3.3
        yield 40,14*side,3.3
        for x in (-129,-117):yield x,21*side,3.3
    for x in (40,48):yield x,7,2.2
''' +s[s.index('def gear():'):]
s=s[:s.index('def gear():')]+s[s.index('def skin('):]
s=s.replace("    case()\n    gear()","    case()\n    gear()").replace('def save():','''def save():
    for name in ['case_ash','case_tray','head_core','head_cap','base_rail_1','head_rail_1','arm_0_0_1','arm_1_0_1','crank_plate_1','base_anchor_1','base_latch_plate','base_switch_mount','base_ring','base_stop_1','base_pillar_1','base_spacer_48_1']:
        if name in parts:cq.exporters.export(parts[name][1],str(cad/'parts'/f'{name}.step'))''')
s=s.replace('def skin(',Path('build/gear.txt').read_text()+'\ndef skin(')
s=s.replace("if 'space' in name","if 'space' in name or name.startswith(('fixedeye','moving','pin','cross'))")
Path('design/model.py').write_text(s)
