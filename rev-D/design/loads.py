"""Planar equilibrium of one bank. All input resistance is at the cap.
Units are mm and N. Split total weight equally. No side or impact loading.
"""
import numpy as np
from motion import geometry,actuator,OPEN,PRESS,X,Z
from pathlib import Path
import csv
def forces(lift,drag=.20,mass=.145,xload=0,mu=0,slot_mu=None):
    # Unknowns: 16 internal pin force pairs, 2 ground/2 head connections
    # (the two sliders transmit one normal each) and a common actuator pull.
    # Each bar and the cap supply X, Z and moment equilibrium equations.
    h,w,a=geometry(lift)
    u,v,_,alpha,lever=actuator(lift)
    # 72 g moving bars and internal hardware apportioned to 24 bar centres
    bar=.072*9.81/24
    loads=(mass*9.81-12*bar+drag)/2
    rhs=np.zeros((13,3))
    rhs[:12,1]=bar
    rhs[12,1]=loads
    centers=[(X+w/2,Z+h*(i//2+.5)) for i in range(12)]+[(xload,Z+6*h)]
    rates=[1,-1]*6+[0,0]
    A=np.zeros((13,3,39))
    edges=[]
    def apply(i,pt,k,fx,fz):
        if i<0:return
        x,z=pt
        x0,z0=centers[i]
        A[i,:,k]+=(fx,fz,(x-x0)*fz-(z-z0)*fx)
    def pin(name,i,j,pt,slot=False):
        k=sum(1 if e[4] else 2 for e in edges)
        # During opening the sliding pin travels left. Rail friction points right.
        f=(mu if slot_mu is None else slot_mu)
        if slot:
            # Use the non-sliding solution on each end to initialise the active flank.
            sign=-1 if j<0 else -1
            apply(i,pt,k,f,sign)
            apply(j,pt,k,-f,-sign)
        else:
            for n,(fx,fz) in enumerate([(1,0),(0,1)]):
                apply(i,pt,k+n,fx,fz)
                apply(j,pt,k+n,-fx,-fz)
        edges.append((name,i,j,k,slot))
    for i in range(6):
        pin('centre'+str(i),2*i,2*i+1,centers[2*i])
        if i:
            pin('L'+str(i),2*i-1,2*i,(X,Z+i*h))
            pin('R'+str(i),2*i-2,2*i+1,(X+w,Z+i*h))
    pin('base',0,-1,(X,Z))
    pin('base_slide',1,-1,(X+w,Z),True)
    pin('head',11,12,(X,Z+6*h))
    pin('head_slide',10,12,(X+w,Z+6*h),True)
    apply(0,(u,v),38,-np.cos(alpha),-np.sin(alpha))
    A=A.reshape(39,39)
    torque=np.zeros_like(rhs)
    # Fixed-point kinetic friction at each bearing. Use Ø3 and relative rotation.
    # Static breakaway, sticking, compliance, washer face loads and skew excluded.
    for n in range(60):
        sol=np.linalg.solve(A,(rhs-torque).ravel())
        old=torque.copy()
        torque.fill(0)
        reactions={}
        for name,i,j,k,sl in edges:
            reaction=sol[k] if sl else np.hypot(sol[k],sol[k+1])
            if sl and reaction<0:raise ValueError((name,reaction,lift,mu))
            reactions[name]=reaction
            resist=-np.sign(rates[i]-rates[j])*mu*1.5*reaction
            torque[i,2]+=resist
            if j>=0:torque[j,2]-=resist
        if max(abs((torque-old).ravel()))<1e-8:break
    else:raise ValueError('no convergence')
    pull=2*sol[38]
    if mu==0 and not slot_mu:
        assert abs(pull*lever/(6*w)-mass*9.81-drag)<1e-6
    return pull,reactions
if __name__=='__main__':
    with open('cad/bearing-loads.csv','w') as file:
        out=csv.writer(file)
        out.writerow(['lift_mm','assumed_mu','combined_pull_required_N','spring_95pct_N','head_reserve_N','largest_joint_N_per_bank','max_joint_name','base_slide_N','head_slide_N'])
        for mu in [0,.03,.06,.10,.15,.20,.30]:
            worst=100
            largest=0
            for s in np.linspace(PRESS,OPEN,241):
                pull,reactions=forces(s,mu=mu)
                l=actuator(s)
                supply=.95*(34+1.05*(l[2]-78))
                spare=(supply-pull)*l[4]/(6*geometry(s)[1])
                high=max(reactions,key=reactions.get)
                out.writerow([round(n,5) for n in (s,mu,pull,supply,spare,reactions[high])]+[high,round(reactions['base_slide'],5),round(reactions['head_slide'],5)])
                worst=min(worst,spare)
                largest=max(largest,reactions[high])
            file.flush()
            print('mu',mu,'min reserve',round(worst,3),'N, peak joint',round(largest,1),'N')
