"""Lengths in mm. Lift is vertical cap displacement from latched position."""
from math import asin,cos,sqrt,pi
L=70.
X=-35.
Z=16.
H=39.
PRESS=-1.8
OPEN=294.
FOLDS=30
FACET=7.45
ROOT=46.4

def geometry(lift):
    h=(H+lift)/6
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
    dz=(55+lift)/(2*FOLDS)
    radial=sqrt(FACET**2-dz**2)
    return [(ROOT+(j%2)*radial,5+j*dz) for j in range(2*FOLDS+1)]

def budget(lift,mass=.120,drag=.26):
    h,w,a=geometry(lift)
    # One shaft spring. Approximate body-only rate in N mm / rad.
    k=206000*2.15**4/(64*17.6*9)
    torque=790-k*(a-geometry(0)[2])
    jac=6*w
    margin=torque-(mass*9.81+drag)*jac
    speed=margin/520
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
