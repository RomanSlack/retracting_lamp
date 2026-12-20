import ezdxf
from math import sqrt
from pathlib import Path
from ezdxf import bbox
for p in range(40,101):
 d=ezdxf.readfile(f'build/qaF/exports/{p}.dxf')
 assert not d.audit().errors and d.units==4
 v=[q for q in d.modelspace() if q.dxftype()=='LWPOLYLINE' and q.has_arc]
 assert len(v)==4
 for q in v:
    x=q[0][0]-5-.125
    lift=5*sqrt(4900-x*x)-39
    assert abs(lift-p*2.96)<.0001
 for rail in ['base','top']:
    if p in [40,80,85,86,100]:
        z=ezdxf.readfile(f'variants/{p}pct/cad/profiles/rail_{rail}.dxf')
        centers=[a.dxf.center.x for a in z.modelspace() if a.dxftype()=='ARC' and abs(a.dxf.radius-1.625)<.0001]
        assert min(abs(q[0][0]-40-a) for a in centers)<.0001
print('244 slot geometries verified. Both generated CAD rail profiles matched exports at all five built settings.')
