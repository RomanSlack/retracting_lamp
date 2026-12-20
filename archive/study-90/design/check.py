"""Nominal interference and sensitivity checks for the prototype."""
from model import *
from itertools import combinations
def check(lift):
    objs=dict((name,s) for name,_,s in placed(lift))
    boxes={n:s.BoundingBox() for n,s in objs.items()}
    conflicts=[]
    for n,m in combinations(objs,2):
        a,b=boxes[n],boxes[m]
        if any(getattr(a,i+'min')>=getattr(b,i+'max')-1e-6 or getattr(b,i+'min')>=getattr(a,i+'max')-1e-6 for i in 'xyz'):continue
        v=objs[n].intersect(objs[m]).Volume()
        if v>1e-5:conflicts.append((n,m,round(v,5)))
    print('Lift',lift,'mm, rigid volume overlaps (mm^3)',conflicts,flush=True)
    return len(conflicts)
if __name__=='__main__':
    case()
    gear()
    count=0
    for lift in [PRESS,0,1,5,10,15,20,25,30,35,40,45,50,55,60,65,70,75,80,85,90]:
        count+=check(lift)
    print('Total rigid conflicts:',count)
    with open('cad/travel.csv','w') as f:
        out=csv.writer(f)
        out.writerow(['lift_mm','angle_deg','slider_x_mm','same_plane_gap_mm','torque_Nmm','spring_lift_N','net_Nmm','omega_rad_s','extra_drag_to_stall_N'])
        rows=[]
        for i in range(919):
            s=PRESS+i/10
            h,w,a=geometry(s)
            t,F,m,v=budget(s)
            assert abs(h*h+w*w-L*L)<1e-7
            row=[s,math.degrees(a),X+w,h*w/L-6,t,F,m,v,m/(3*w)]
            rows.append(row)
            out.writerow([round(x,6) for x in row])
        print('Column minima',list(map(min,zip(*rows))))
        print('Column maxima',list(map(max,zip(*rows))))
        print('Nominal time',opening()[-1][0])
    for state in ['open','closed']:
        s=cq.importers.importStep(str(cad/f'Ori-{state}.step'))
        solids=s.solids().vals()
        print(state,len(solids),'valid solids',sum(i.isValid() for i in solids))
        assert len(solids)==73 and all(i.isValid() for i in solids)
    assert count==0
