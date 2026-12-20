from pathlib import Path
p=Path('design/model.py')
s=p.read_text().replace('axle(23.1,14)','tube(1.5,-22.95,22.95,14)').replace('axle(19.7,hx,hz)','tube(1.5,-19.55,19.55,hx,hz)').replace('box(6.9,7.9,12,-4,0,40.6)','box(6.9,7.9,12,-4,0,40.6,.5)').replace('44,7,5','45,7,5').replace('40,48','41,49').replace('12.7,41,','12.7,42,').replace('42.75','43.75')
s=s.replace("    add('crank_drivepin'", """            b=(17.5 if tier==pos==0 else (20.9 if inner==23 else 23.1))
            add(f'pin_{tier}_{pos}_inner','al',tube(2.5,-b,b).cut(tube(1.55,-b-1,b+1)))
    for side in (-1,1):
        lo,hi=sorted((19.7*side,20.9*side))
        for x in (0,14):
            add(f'crank_shim_{side}_{x}','al',tube(2.35,lo,hi,x).cut(tube(1.55,lo-.1,hi+.1,x)))
    add('crank_spacer','al',tube(2.45,-17.5,17.5,14).cut(tube(1.55,-18,18,14)))
    add('crank_drivepin'""")
s=s.replace("(-17.45,-12.1),(-5.9,5.9),(12.1,17.45)","(-17.45,-12.1),(-5.9,5.9),(12.1,17.45)")
s=s.replace("    # Clip-in", """    for side in (-1,1):
        lo,hi=sorted((17.45*side,17.95*side))
        add(f'base_anchor_shim_{side}','al',tube(2.4,lo,hi,*ANCHOR).cut(tube(1.55,lo-.1,hi+.1,*ANCHOR)))
    # Clip-in""")
s=s.replace("def skin(lift):", """def fixings():
    # Thread engagement is shown at tap-drill diameter, with head and tip envelopes.
    def flat(x,y,z,m,length,up=True):
        r=1.99 if m==2 else 2.98
        shank=.79 if m==2 else 1.24
        a=cq.Solid.makeCone(r,m/2,r-m/2,(0,0,0)).fuse(post(shank,r-m/2,length,0,0))
        if not up:a=a.rotate((0,0,0),(1,0,0),180)
        return a.translate((x,y,z))
    for j,(x,y,d) in enumerate(holes()):
        add(f'base_trayfix_{j}','steel',flat(x,y,2,2 if d<3 else 3,8 if d<3 else 10))
    for side in (-1,1):
        for x in (-22,-5):
            add(f'head_capfix_{side}_{x}','steel',flat(x,29*side,64,2,8,False))
        for x in (-48,48):
            add(f'base_ringfix_{side}_{x}','steel',flat(x,40*side,48,3,8,False))
        y=14*side
        add(f'base_latchfix_{side}','steel',post(1.24,44.6,52.6,-4,y).fuse(post(2.75,52.6,54.25,-4,y)))
        add(f'head_strikefix_{side}','steel',post(.83,58,63.5,-4,y))
        for y in (-34,34):
            add(f'case_woodfix_{side}_{y}','steel',cq.Solid.makeCone(3,1.03,1.97,(161*side,y,2)).fuse(post(1.03,3.97,14,161*side,y)))
    for z in (18,24.5):
        add(f'base_switchfix_{z}','steel',tube(.98,-1.8,14.2,43.75,z).fuse(tube(1.95,-3.4,-1.8,43.75,z),tube(2.3,10,12.8,43.75,z)))
def skin(lift):""")
s=s.replace('    gear()\n    save()', '    gear()\n    fixings()\n    save()')
p.write_text(s)
p=Path('design/check.py')
s=p.read_text().replace('    gear()','    gear()\n    fixings()')
p.write_text(s)
