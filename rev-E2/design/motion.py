"""Rev E geometry. Millimetres, newtons, radians. X left to right, Z from table."""
from math import asin,cos,sin,sqrt,pi,hypot,atan2,radians
L=70.
X=-35.
Z=16.
H=39.
PRESS=-1.8
from os import environ
RISE_PERCENT=int(environ.get("ORI_RISE_PERCENT", "80"))
if not 40 <= RISE_PERCENT <= 100:raise ValueError("Pick a whole percentage from 40 through 100")
OPEN=296.*RISE_PERCENT/100
FOLDS=26
FACET=7.45
ROOT=46.4
ANGLE=radians(65)
R=20.
ANCHOR=(-126.,37.)
def geometry(lift):
    h=(H+lift)/5
    return h,sqrt(L*L-h*h),asin(h/L)
def actuator(lift):
    ang=ANGLE+geometry(lift)[2]
    x,z=X+R*cos(ang),Z+R*sin(ang)
    dx,dz=x-ANCHOR[0],z-ANCHOR[1]
    angle=atan2(dz,dx)
    return x,z,hypot(dx,dz),angle,R*sin(ang-angle)
def pose(name,lift):
    h,w,a=geometry(lift)
    p=name.split('_')
    if p[0]=='arm':
        return X,Z+h*(int(p[1])+int(p[2])),a*(1-2*int(p[2]))
    if p[0]=='pin':
        return X+w*int(p[2]),Z+h*int(p[1]),0
    if p[0]=='cross':
        return X+w/2,Z+h*(int(p[1])+.5),0
    if p[0]=='head':return 0,lift,0
    if p[0]=='crank':return X,Z,a
    if p[0]=='moving':return *actuator(lift)[:2],actuator(lift)[3]
    if p[0]=='fixedeye':return *ANCHOR,actuator(lift)[3]
    return 0,0,0
def ribs(lift):
    dz=(12+lift)/(2*FOLDS)
    radial=sqrt(FACET**2-dz**2)
    return [(ROOT+(j%2)*radial,48+j*dz) for j in range(2*FOLDS+1)]
def budget(lift,mass=.145,drag=.36,c=3.2):
    h,w,a=geometry(lift)
    _,_,length,_,lever=actuator(lift)
    load=34+1.05*(length-78)
    torque=load*lever
    jac=5*w
    margin=torque-(mass*9.81+drag)*jac
    return torque,torque/jac,margin,margin/(c*lever**2)
def opening():
    out=[(0,PRESS)]
    for i in range(600):
        s=PRESS+(OPEN-PRESS)*(i+1)/600
        t,prev=out[-1]
        out.append((t+(geometry(s)[2]-geometry(prev)[2])/budget((prev+s)/2)[-1],s))
    return out
