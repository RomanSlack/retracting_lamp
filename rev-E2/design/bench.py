"""Estimate lift load from the moving solids. Output checks and a blank bench record."""
import csv
from math import sin,cos
from model import case,gear,fixings,parts,cad,pose,OPEN,PRESS,geometry,actuator,grips
def moving(name):
    if name.startswith(('arm','head_rail')):return 2.70
    if name=='head_core':return .70
    if name=='head_cap':return .60
    if name=='head_dot':return 8.50
    if name.startswith(('head_strike_space','moving_sleeve')):return 1.4
    if 'inner' in name or name=='crank_spacer':return 2.70
    if name.startswith(('pin_','cross_','crank_','head_')):
        return 1.4 if any(s in name for s in ['inner','bush','shim','spacer']) else 7.85
    return 0
def weight_table():
    data=[]
    with (cad/'moving-load.csv').open('w') as fp:
        f=csv.writer(fp)
        f.writerow(['part','assumed_density_g_cm3','mass_g','effective_closed_g','effective_open_g'])
        for name,(_,obj) in parts.items():
            rho=moving(name)
            if not rho:continue
            m=obj.Volume()*rho/1000
            c=obj.Center()
            def height(s):
                _,z,a=pose(name,s)
                return z+c.x*sin(a)+c.z*cos(a)
            def equivalent(s):return m*(height(s+.001)-height(s-.001))/.002
            row=[equivalent(0),equivalent(OPEN)]
            f.writerow([name,rho,round(m,5),*map(lambda v:round(v,5),row)])
            data.append(row)
    print('Equivalent rigid load g at closed and open',*[round(sum(v),2) for v in zip(*data)])
def checks():
    with (cad/'bench-record.csv').open('w') as fp:
        f=csv.writer(fp)
        f.writerow(['lift_mm','top_from_table_mm','eye_spacing_mm','nominal_up_N','minus5pct_up_N','target_max_resistance_N_for_0.30N_reserve','measured_up_pull_N_no_spring_or_damper','left_right_skew_mm','notes'])
        for i in range(11):
            s=i*OPEN/10
            _,_,span,_,lever=actuator(s)
            force=(34+1.05*(span-78))*lever/(5*geometry(s)[1])
            f.writerow([round(v,3) for v in (s,s+66,span,force,.95*force,.95*force-.30)]+['','',''])
    with (cad/'sensitivity.csv').open('w') as fp:
        f=csv.writer(fp)
        f.writerow(['equivalent_g','drag_N','spring_fraction','min_surplus_N','predicted_sec_or_stall'])
        for g,drag,fraction in [(145,.36,1),(145,.36,.95),(165,.55,.95),(185,.70,.95)]:
            dt=0
            margins=[]
            for i in range(1200):
                ds=(OPEN-PRESS)/1200
                s=PRESS+(i+.5)*ds
                _,_,span,_,lever=actuator(s)
                jac=5*geometry(s)[1]
                margin=fraction*(34+1.05*(span-78))*lever/jac-g*.00981-drag
                margins.append(margin)
                if margin>0:dt+=3.2*(lever/jac)**2*ds/margin
            result=[g,drag,fraction,round(min(margins),3),round(dt,2) if min(margins)>0 else 'stall']
            f.writerow(result)
            print(result)
    # Every pair of heads lies outside the other's Y interval, independent of crank angle.
    gap=23.1-grips['knee']/2-.8-(grips['pull']/2+.6)
    assert gap>.7
    print('Minimum axial separation of pull head and inner knee head planes',round(gap,3),'mm')
    assert abs(grips['drive']/2+.6-22.9)<1e-6
    print('Drive head inset from nominal arm face 0.100 mm')
if __name__=='__main__':
    case()
    gear()
    fixings()
    weight_table()
    checks()
