"""Carving and seasonal movement checks in mm. Change coefficients from FPL table 13-5."""
from model import pattern_points,cad
from math import hypot
from itertools import combinations
import csv,ezdxf

def distances(p,q):
    for a,b in zip(p,p[1:]+p[:1]):
        x,y=a
        dx,dy=b[0]-x,b[1]-y
        for u,v in q:
            k=max(0,min(1,((u-x)*dx+(v-y)*dy)/(dx**2+dy**2)))
            yield hypot(x+k*dx-u,y+k*dy-v)
def separation(p,q):
    gaps=[]
    for poly in (p,q):
        for a,b in zip(poly,poly[1:]+poly[:1]):
            dx,dy=b[0]-a[0],b[1]-a[1]
            left,right=([dx*y-dy*x for x,y in pts] for pts in (p,q))
            gaps.extend([min(left)-max(right),min(right)-max(left)])
    assert max(gaps)>0
    return min(*distances(p,q),*distances(q,p))
if __name__=='__main__':
    elements=list(pattern_points())
    d=ezdxf.new('R2013',units=4)
    m=d.modelspace()
    for layer,col in [('FACE',8),('OUTLINES',7),('APEX',1)]:d.layers.add(layer,color=col)
    m.add_lwpolyline([(0,0),(360,0),(360,64),(0,64)],close=True,dxfattribs={'layer':'FACE'})
    with open(cad/'carving.csv','w') as fp:
        out=csv.writer(fp)
        out.writerow(['chip','tip_x_from_left','tip_z_from_wood_bottom','target_depth','left_x','left_z','top_x','top_z','right_x','right_z','bottom_x','bottom_z'])
        for i,(pts,(x,z),depth) in enumerate(elements):
            xy=[(x+180,z-2) for x,z in pts]
            out.writerow([i+1,*[round(t,3) for t in [x+180,z-2,depth,*[t for pt in xy for t in pt]]]])
            m.add_lwpolyline(xy,close=True,dxfattribs={'layer':'OUTLINES'})
            m.add_point((x+180,z-2),dxfattribs={'layer':'APEX'})
    path=cad/'hand-transfer.dxf'
    d.saveas(path)
    assert not ezdxf.readfile(path).audit().errors
    gap=min(separation(a[0],b[0]) for a,b in combinations(elements,2))
    depth=max(q[2] for q in elements)
    print('chips',len(elements),'minimum ridge',round(gap,3),'deepest chip',round(depth,3))
    assert gap>2 and depth<1.30
    # Assume dry cherry fitted at 9% moisture. Grain runs in X, width Y radial.
    # Also test tangential width as an adverse orientation, not a recommended substitute.
    with open(cad/'case-fit.csv','w') as fp:
        out=csv.writer(fp)
        out.writerow(['width_direction','moisture_pct','opening_mm','cap_min_one_side_gap','tray_min_one_side_gap','outer_screw_y_travel','remaining_slot_end_play','deck_relative_to_flush','min_residual_wall_at_chip'])
        for label,k,vertical in [('radial',.00126,.00248),('tangential',.00248,.00126)]:
            for mc in range(6,15):
                movement=k*(mc-9)
                opening=112.6*(1+movement)
                # Size and finish tolerances after finishing. Offset budgets include assembly skew.
                cap=(opening-.10-110.10)/2-.50
                tray=(117*(1+movement)-.15-114.15)/2-.25
                travel=34*abs(movement)
                spare=(7.6-.1-5.05)/2-travel-.2
                deck=61*vertical*(mc-9)
                back=5.6*(1+movement)-.20-1.4
                assert min(cap,tray,spare)>0 and back>3.90
                out.writerow([label,mc,*[round(r,4) for r in [opening,cap,tray,travel,spare,deck,back]]])
                if mc in (6,12,14):print(label,mc,'gap',round(cap,3),'tray',round(tray,3),'deck delta',round(deck,3))
