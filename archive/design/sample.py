"""Make a one-joint sample from the five separate quotation solids."""
from itertools import combinations
from model import *
def make(spread,angle,write=False):
    scene={}
    for ref,stem,mat,y,factor in [(7,'knee_pin','steel',0,-1.8),(2,'arm_0_0_1','bronze',-1.1,-.84),(10,'cross_1_1_shim','black',0,0),(1,'arm_1_0_1','al',1.1,.84),(9,'pin_screw','steel',0,1.67)]:
        if stem not in raw:
            raw[stem]=cq.importers.importStep(str(cad/'parts'/(stem+'.step'))).solids().val()
        s=raw[stem]
        if ref in (1,2):
            s=s.translate((-35,-22,0)).rotate((0,0,0),(0,1,0),-angle if ref==2 else angle)
        elif ref==10:
            s=s.translate((0,-23.1,0))
        s=s.translate((0,y+factor*spread,0))
        scene[f'{ref:02}_{stem}']=mat,s
    for (_,a),(_,b) in combinations(scene.values(),2):assert a.intersect(b).Volume()<1e-6
    if write:
        asm=cq.Assembly(name='Joint')
        for name,(mat,s) in scene.items():
            asm.add(s,name=name,color=cq.Color(*(v/255 for v in bytes.fromhex(colors[mat]))))
        dest=cad/('Sample-exploded.step' if spread else 'Sample-assembled.step')
        asm.export(str(dest))
        solids=cq.importers.importStep(str(dest)).solids().vals()
        assert len(solids)==5 and all(s.isValid() for s in solids)
        print(dest,len(solids),'valid solids')
    return scene
if __name__=='__main__':
    raw={}
    for a in (6.1,10,20,40,52,73):make(0,a)
    make(0,31,True)
    make(23,31,True)
    print('Six test angles plus both sample files passed')
