"""Lengths in mm. Lift is vertical cap displacement from latched position."""
from math import asin,cos,sqrt,pi
L=48.
X=-23.
Z=14.
H=27.
PRESS=-1.8
OPEN=90.
FOLDS=12
FACET=7.45
ROOT=35.6

def geometry(lift):
    h=(H+lift)/3
    return h,sqrt(L*L-h*h),asin(h/L)

def pose(name,lift):
    h,w,a=geometry(lift)
    p=name.split('_')
    if p[0]=='arm':
        i=int(p[1])
        down=int(p[2])
        return X, Z+h*(i+down), a*(1-2*down)
    if p[0]=='pin':
        i=int(p[1])
        return X+w*int(p[2]), Z+h*i, 0
    if p[0]=='cross':
        return X+w/2,Z+h*(int(p[1])+0.5),0
    if p[0]=='head':
        return 0,lift,0
    return 0,0,0

def ribs(lift):
    dz=(41+lift)/(2*FOLDS)
    radial=sqrt(FACET**2-dz**2)
    return [(ROOT+(j%2)*radial,5+j*dz) for j in range(2*FOLDS+1)]

def budget(lift,mass=.070,drag=.18):
    h,w,a=geometry(lift)
    # Two springs. Approximate body-only rate in N mm / rad.
    k=206000*1.05**4/(64*10*8)
    torque=178-2*k*(a-geometry(0)[2])
    jac=3*w
    margin=torque-(mass*9.81+drag)*jac
    speed=margin/95
    return torque,torque/jac,margin,speed

def opening():
    # First-order viscous balance after release. Midpoint time quadrature.
    out=[(0,PRESS)]
    for i in range(600):
        s=PRESS+(OPEN-PRESS)*(i+1)/600
        t,prev=out[-1]
        a0=geometry(prev)[2]
        a1=geometry(s)[2]
        out.append((t+(a1-a0)/budget((prev+s)/2)[-1],s))
    return out
