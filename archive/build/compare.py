from pathlib import Path
import numpy as np
from math import *
for stages in (6,5,4):
    for length in ([70] if stages!=4 else [70,75,78]):
        s=Path('design/loads.py').read_text().split("if __name__")[0]
        n=2*stages
        s=s.replace('12*bar',str(n)+'*bar').replace('13,3',str(n+1)+',3').replace('39',str(3*(n+1))).replace('38',str(3*(n+1)-1)).replace('6*h',str(stages)+'*h').replace('6*w',str(stages)+'*w').replace('range(12)','range('+str(n)+')').replace('range(6)','range('+str(stages)+')').replace('[:12','[:'+str(n)).replace('[12,','['+str(n)+',').replace(']*6',']*'+str(stages)).replace('11,12,',str(n-1)+','+str(n)+',').replace('10,12,',str(n-2)+','+str(n)+',')
        exec(s)
        X=-length/2
        def geometry(lift):
            h=(39+lift)/stages
            return h,sqrt(length**2-h*h),asin(h/length)
        def actuator(lift):
            ang=radians(65)+geometry(lift)[2]
            x,z=X+22*cos(ang),16+22*sin(ang)
            dx,dz=x+123,z-37
            angle=atan2(dz,dx)
            return x,z,hypot(dx,dz),angle,22*sin(ang-angle)
        print(stages,length,'pressed / open eye',round(actuator(-1.8)[2],1),round(actuator(236.8)[2],1))
        for mu in [.03,.06,.1,.12,.15]:
            spare=100
            peak=0
            for lift in np.linspace(-1.8,236.8,41):
                try:q,r=forces(lift,mu=mu)
                except ValueError:spare=-100;break
                _,w,_=geometry(lift)
                _,_,l,_,lever=actuator(lift)
                spare=min(spare,(.95*(34+1.05*(l-78))-q)*lever/(stages*w))
                peak=max(peak,max(r.values()))
            print(mu,round(spare,2),round(peak,1))
