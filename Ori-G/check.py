"""Concentric fit checks and spring/air sensitivity. CAD coordinates in mm."""
from lift import *
from itertools import combinations
from functools import lru_cache
o=setup()
o['case']=shell('before_carving')
# Static and pairwise relative travel checks. The reference helix and thin shade
# are separately bounded below. Include every stop transition and press.
@lru_cache(None)
def conflict(a,b,d):
    s,t=o[a],o[b].translate((0,0,d))
    u,v=s.BoundingBox(),t.BoundingBox()
    if any(getattr(u,k+'max')<getattr(v,k+'min')+1e-5 or getattr(v,k+'max')<getattr(u,k+'min')+1e-5 for k in 'xyz'):return 0
    return s.intersect(t).Volume()
def check():
    positions=sorted({-1.8,0,rise,*[i*pitch-3.5 for i in range(1,7)],*[rise*i/48 for i in range(1,48)]})
    with open('study/fit.csv','w') as f:
        w=csv.writer(f)
        w.writerow(['lift_mm','max_intersection_mm3','pair_checks_in_cache'])
        for l in positions:
            worst=0
            for a,b in combinations(o,2):
                v=conflict(a,b,round(move(b,l)-move(a,l),7))
                if v>1e-4:raise ValueError((a,b,l,v))
                worst=max(worst,v)
            w.writerow([l,worst,conflict.cache_info().currsize])
            f.flush()
    print(len(positions),'poses',conflict.cache_info(),flush=True)
def budget():
    volume=sum(s.Volume() for k,s in o.items() if k.startswith('guide'))
    print('Printed guide set cm3',volume/1000,'PETG g at 1.27',volume*.00127)
    # Nominal mass of moving cap, metal dot, strike, mounting, magnet, seat and bonds.
    top=o['cap'].Volume()*.00060+o['brass'].Volume()*.0085+o['top-seat'].Volume()*.00127+5
    # One closed turn per end plus 18 active. Rate is a first-order estimate.
    D,d,n,L=73,1.63,18,535
    k=79000*d**4/(8*n*D**3)
    coil=math.hypot(20*math.pi*D,L)*math.pi*d*d/4*.00785
    print('coil g, k N/mm, press N, closed N, raised N, wire stack mm',coil,k,*[k*(L-52-l) for l in [-1.8,0,rise]],20*d)
    print('Slenderness, spring index, seat depth clearance radial, guide clearance radial',L/D,D/d,37.7-(D+d)/2,(D-d)/2-22.4-math.hypot(10.1,5.6))
    print('top group g',top,'energy J',k*rise*(L-52-rise/2)/1000)
    print('stop overlap mm',50-pitch,'stroke per stage mm',pitch)
    assert abs(7*pitch-3.5-rise)<1e-8
    masses=[o['guide-'+str(i)].Volume()*.00127 for i in range(8)]
    with open('study/air.csv','w') as f:
        w=csv.writer(f)
        w.writerow(['spring_fraction','resistance_N','vent_diameter_mm','equivalent_leak_mm2','final_equiv_g','min_reserve_N','seconds_or_stall'])
        for frac,drag in [(1,.25),(.95,.4),(.95,.65)]:
            for v,leak in [(7,0),(8,0),(9.5,0),(9.5,20),(9.5,50)]:
                time=0
                for j in range(600):
                    l=rise*(j+.5)/600
                    moving=sum(masses[i] for i in range(1,8) if move('guide-'+str(i),l)>0)
                    mass=top+moving+.5*(coil+28)
                    net=frac*k*(L-52-l)-mass*.00981-drag
                    if net<=0:continue
                    # Constant 100 mm square effective pressure area, sharp orifice,
                    # density 1.20 kg/m^3. Excludes inertia and pressure transients.
                    velocity=.62*(math.pi*v*v/4+leak)*1e-6*math.sqrt(2*net/.01/1.20)/.01
                    time+=rise/600/1000/velocity
                w.writerow([frac,drag,v,leak,round(mass,2),round(net,3),round(time,2) if net>0 else 'stall'])
    print('radial ledge clearance 0.50 mm. Worst gap with 0.15 error per opposed face',.5-2*.15)
    print('max full lift shift for 0.15 radial error per face on 45 degree seats',7*.30)
    print('max folded radius',47.2+math.sqrt(7.45**2-((55-1.8)/60)**2),'min shade to LED radial gap',47.2-.09-46.1)
    print('Minimum rigid post to sleeve clearance', (56-2*7*2.9-2.4-12)/2)
    print('min cap edge gap at 6 pct, matched radial, 0.50 off center',((112.6-.1)-(110+.1))*(1-.00126*3)/2-.5)
if __name__=='__main__':
    budget()
    check()
