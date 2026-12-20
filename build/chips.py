from math import *
from itertools import combinations
def chips(k=1):
 for j in range(-2,3):
    for i in range(-10,11):
        x=i*16+(j%2)*8
        if abs(x)>166:continue
        z=33+j*8.8+2.8*sin(.037*x+.5*j)
        size=k*(.8+.19*cos(x*.047-j*.81))*(1-abs(j)*.045)
        tilt=.96*cos(.037*x+.5*j)*k
        yield [(x-7.55*size,z-tilt),(x,z+4.35*size),(x+7.55*size,z+tilt),(x,z-4.35*size)]
def distances(p,q):
 for a,b in zip(p,p[1:]+p[:1]):
    x,y=a
    dx,dy=b[0]-x,b[1]-y
    for u,v in q:
        k=max(0,min(1,((u-x)*dx+(v-y)*dy)/(dx**2+dy**2)))
        yield hypot(x+k*dx-u,y+k*dy-v)
for k in [1,.98,.96,.94,.92,.90,.88]:
 pts=list(chips(k))
 d=[min(*distances(p,q),*distances(q,p)) for p,q in combinations(pts,2)]
 print(k,len(pts),round(min(d),3),sum(t<1 for t in d))
