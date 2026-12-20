"""Static drive-arm screening model. Constant strain triangles in plane stress.
Assume half-cosine radial pressure on each loaded half-bore. No bolt pretension.
The counterbore is represented by a locally thinner membrane.
"""
import csv
from pathlib import Path
import numpy as np
import triangle
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu
from loads import forces,actuator,geometry,OPEN,PRESS
def mesh(N,width):
    pts=[]; segments=[]; bores=[]
    def polygon(x,y):
        start=len(pts)
        pts.extend(zip(x,y))
        end=len(pts)
        segments.extend((i,i+1 if i+1<end else start) for i in range(start,end))
    a=np.arange(N)*2*np.pi/N
    b=np.linspace(-np.pi/2,np.pi/2,N//2+1)
    x=np.cos(b)*width/2
    y=np.sin(b)*width/2
    polygon(np.r_[70+x,-x],np.r_[y,-y])
    for cx in (0,14,35,70):
        bores.append(np.arange(N)+len(pts))
        polygon(cx+1.52*np.cos(a),1.52*np.sin(a))
    polygon(14+2.10*np.cos(a),2.10*np.sin(a))
    tri=triangle.triangulate(dict(vertices=pts,segments=segments,holes=[[x,0] for x in [0,14,35,70]]),'pq28a%.8f'%(0.04*(48/N)**2))
    return tri['vertices'],tri['triangles'],bores
def solve(N,width,plot=None):
    V,T,bores=mesh(N,width)
    centroid=V[T].mean(axis=1)
    x,y=V[T].transpose(2,0,1)
    dx=np.roll(x,-1,1)-np.roll(x,1,1)
    dy=np.roll(y,-1,1)-np.roll(y,1,1)
    area=(x*dy).sum(axis=1)*.5
    assert min(area)>0
    thick=np.where(np.linalg.norm(centroid-[14,0],axis=1)<2.1,1.2,2.)
    B=np.zeros((len(T),3,6))
    B[:,0,::2]=B[:,2,1::2]=dy
    B[:,1,1::2]=B[:,2,::2]=-dx
    B/=2*area[:,None,None]
    E,nu=69000.,.33
    C=E/(1-nu**2)*np.array([[1,nu,0],[nu,1,0],[0,0,(1-nu)/2]])
    K=(B.transpose(0,2,1)@C@B)*(area*thick)[:,None,None]
    d=(2*T[:,:,None]+[0,1]).reshape(-1,6)
    M=coo_matrix((K.ravel(),(np.repeat(d,6,axis=1).ravel(),np.tile(d,(1,6)).ravel())),shape=(2*len(V),)*2).tocsc()
    # Three rigid-body degrees suppressed on an equilibrated free link.
    free=np.ones(len(V)*2,dtype=bool)
    free[[bores[0][0]*2,bores[0][0]*2+1,bores[3][0]*2+1]]=False
    factor=splu(M[free][:,free])
    angle=np.arange(N)*2*np.pi/N
    radial=np.c_[np.cos(angle),np.sin(angle)]
    # Diametrically opposite nodes give an exact force resultant.
    for s in [PRESS,0,25,60,118.4,180,OPEN]:
        _,_,span,_,lever=actuator(s)
        load=1.05*(34+1.05*(span-78))*lever/(5*geometry(s)[1])
        applied=forces(s,drag=load-.145*9.81,drive=True)
        f=np.zeros(2*len(V))
        for indices,force in zip(bores,applied):
            f.reshape(-1,2)[indices]=(4/N)*np.maximum(0,radial@force)[:,None]*radial
        u=np.zeros_like(f)
        u[free]=factor.solve(f[free])
        assert np.max(np.abs(M@u-f))<1e-6
        sx,sy,txy=(C@B@u[d][:,:,None])[:,:,0].T
        stress=np.sqrt(sx*sx-sx*sy+sy*sy+3*txy*txy)
        peak=stress.argmax()
        if plot is not None and s==PRESS:plot(V,T,stress)
        yield [N,width,s,len(T),round(stress[peak],3),*np.round(centroid[peak],3),round(max(abs(u)),5),round(max(np.linalg.norm(applied,axis=1)),3)]
if __name__=='__main__':
    file=Path('cad/link-stress.csv')
    cols=['segments_per_bore','width_mm','lift_mm','elements','max_von_mises_MPa','peak_x_mm','peak_z_mm','max_component_rel_to_pins_mm','max_bearing_resultant_N']
    saved=list(csv.reader(file.open()))[1:] if file.exists() else []
    with file.open('a') as fp:
        out=csv.writer(fp)
        if fp.tell()==0:out.writerow(cols)
        for w in [5.2,5.8,6.0]:
            for n in [48,96,144]:
                done={float(r[2]) for r in saved if int(r[0])==n and float(r[1])==w}
                if len(done)==7:continue
                for row in solve(n,w):
                    if row[2] in done:continue
                    out.writerow(row);fp.flush()
                    if row[2]==PRESS:print(row,flush=True)
