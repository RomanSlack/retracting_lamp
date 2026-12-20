"""Regenerate Rev C multi-position clearance checks and round-trip measurements."""
from model import *
from itertools import combinations
cache=set()
def check(lift):
    objs=dict((name,s) for name,_,s in placed(lift))
    boxes={n:s.BoundingBox() for n,s in objs.items()}
    transforms={n:pose(n,lift) for n in objs}
    conflicts=[]
    for n,m in combinations(objs,2):
        if (n,m) in cache: continue
        if transforms[n]==transforms[m] and 'fixedeye_spring_space' not in (n,m):
            if lift==PRESS:cache.add((n,m))
        a,b=boxes[n],boxes[m]
        if any(getattr(a,i+'min')>=getattr(b,i+'max')-1e-6 or getattr(b,i+'min')>=getattr(a,i+'max')-1e-6 for i in 'xyz'):continue
        v=objs[n].intersect(objs[m]).Volume()
        if v>1e-5:conflicts.append((n,m,round(v,5)))
    print('Lift',lift,'mm, rigid volume overlaps (mm^3)',conflicts,flush=True)
    return len(conflicts)
if __name__=='__main__':
    case()
    gear()
    fixings()
    count=0
    for lift in [PRESS,0,1,OPEN,*[OPEN*i/30 for i in range(1,30)]]:
        count+=check(lift)
    print('Total rigid conflicts:',count)
    with open('cad/travel.csv','w') as f:
        out=csv.writer(f)
        out.writerow(['lift_mm','angle_deg','slider_x_mm','same_plane_gap_mm','torque_Nmm','spring_lift_N','net_Nmm','omega_rad_s','extra_drag_to_stall_N','eye_span_mm','spring_N','damper_speed_mm_s','damper_N','height_wood_mm'])
        rows=[]
        for i in range(math.ceil((OPEN-PRESS)*10)+1):
            s=min(OPEN,PRESS+i/10)
            h,w,a=geometry(s)
            t,F,m,v=budget(s)
            _,_,span,_,lever=actuator(s)
            assert abs(h*h+w*w-L*L)<1e-7 and 75<span<100 and m>0
            assert min(r for r,z in ribs(s))-.23>45 and max(r for r,z in ribs(s))<54
            row=[s,math.degrees(a),X+w,h*w/L-5.2,t,F,m,v,m/(6*w),span,t/lever,v*lever,m/lever,64+s]
            rows.append(row)
            out.writerow([round(x,6) for x in row])
        print('Column minima',list(map(min,zip(*rows))))
        print('Column maxima',list(map(max,zip(*rows))))
        print('Nominal time',opening()[-1][0])
    for state in ['open','closed']:
        s=cq.importers.importStep(str(cad/f'Ori-{state}.step'))
        solids=s.solids().vals()
        print(state,len(solids),'valid solids',sum(i.isValid() for i in solids))
        assert len(solids)==len(parts)+1 and all(i.isValid() for i in solids)
        base=solids[0].BoundingBox()
        cap=list(parts).index('head_cap')
        top=solids[cap].BoundingBox()
        print('STEP wood length / height / tabletop height',base.xlen,top.zmax-base.zmin,top.zmax)
        assert abs(base.xlen-360)<.01 and abs(top.zmax-base.zmin-(64+OPEN if state=='open' else 64))<.01
    assert count==0
