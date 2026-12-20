from pathlib import Path
p=Path('design/model.py')
s=Path('rev-C/design/model.py').read_text()
def sub(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
sub("    blank=box(110", """    # The split plane passes through the cable centre. Fit the saddle to a jacket sample.
    for name,base,h,r in [('lower',5,10,1.65),('upper',15,9,1.25)]:
        block=box(22,12,h,-124,44,base,1).cut(tube(1.85,37,51,-124,15))
        for x in [-131,-117]:block=block.cut(post(r,4,25,x,44))
        add('base_cord_'+name,'al',block)
    blank=box(110""")
sub("    for x in (41,49):yield x,7,2.2","""    for x in (41,49):yield x,7,2.2
    for x in (-131,-117):yield x,44,3.3""")
s=s[:s.index('def axle(')]+'''# Barrel lengths are measured between head bearing faces. Both ends are slotted.
grips={'knee':4.36,'rail':62.2,'pull':39.4,'drive':44.6}
def axle(kind):
    half=grips[kind]/2
    rad,height,depth=(2,.6,.25) if kind=='drive' else (2.35,.8,.35)
    def head(side):
        a,b=sorted([side*half,side*(half+height)])
        slot=box(6,depth+.1,.45,0,side*(half+height-depth/2+.05),-.225)
        return tube(rad,a,b).cut(slot.val())
    barrel=tube(1.5,-half,half).fuse(head(-1)).cut(tube(.625,half-3.5,half+.1))
    # Model the threaded overlap at minor diameter, as for the tray screws.
    screw=head(1).fuse(tube(.62,half-2.5,half))
    return barrel,screw
def joint(name,kind,x=0,y=0,z=0):
    for suffix,part in zip(['','_screw'],axle(kind)):
        add(name+suffix,'steel',part.translate((x,y,z)))
''' +s[s.index('def tapped('):]
sub("                add(f'arm_", """                if drive:
                    lo,hi=sorted([side*22.2,side*23.1])
                    arm=arm.cut(tube(2.1,lo,hi,14,0))
                add(f'arm_""")
sub("""            pin=axle(2.18).translate((0,side*23.1,0))
            add(f'cross_{tier}_{side}','al',pin)""","""            joint(f'cross_{tier}_{side}','knee',y=side*23.1)""")
sub("for pos in range(2):add(f'pin_{tier}_{pos}_{side}','gold',pin)","for pos in range(2):joint(f'pin_{tier}_{pos}_{side}','knee',y=side*23.1)")
sub("add(f'pin_{tier}_{pos}_axle','steel',axle(31.1))","joint(f'pin_{tier}_{pos}_axle','rail')")
sub("add('crank_drivepin','steel',tube(1.5,-22.95,22.95,14))","joint('crank_drivepin','drive',14)")
sub("add('crank_pullpin','steel',tube(1.5,-19.55,19.55,hx,hz))","joint('crank_pullpin','pull',hx,0,hz)")
sub('8 if d<3 else 10','8 if d<3 else (20 if y==44 else 10)')
sub("    if name.startswith(('pin','cross')) and not name.endswith(('shim','inner')) and 'bush' not in name:return 'assembled pin and collars'", """    if name.endswith('_screw'):return 'custom M1.6 screw, thread simplified'
    if name.startswith(('pin','cross','crank_drivepin','crank_pullpin')) and not name.endswith(('shim','inner')) and 'bush' not in name:return 'M1.6 tapped barrel'""")
sub("'case_ash','case_tray','head_core'","'case_ash','case_tray','base_cord_lower','base_cord_upper','head_core'")
sub("'base_anchor_pin','crank_drivepin','crank_pullpin','crank_spacer'","'base_anchor_pin','crank_spacer'")
s=s[:s.index("    for label,length")]+"""    for kind in grips:
        pin,screw=axle(kind)
        cq.exporters.export(pin,str(cad/'parts'/f'{kind}_pin.step'))
        if kind in ('knee','drive'):
            cq.exporters.export(screw,str(cad/'parts'/('drive_screw.step' if kind=='drive' else 'pin_screw.step')))
""" +s[s.index("    for state,lift in"): ]
sub('        v,f=s.tessellate(.03,.12)','        v,f=s.tessellate(.03,.12)')
sub('b=s.BoundingBox()','b=cq.BoundBox._fromTopoDS(s.wrapped,tol=1e-7,optimal=True)')
p.write_text(s)
