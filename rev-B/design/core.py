"""Export the raised linkage separately for inspection without hiding parts."""
from model import *
gear()
asm=cq.Assembly(name='Ori_core')
for name,mat,s in placed(OPEN):
    asm.add(s,name=name,color=cq.Color(*(v/255 for v in bytes.fromhex(colors[mat]))))
p=str(cad/'Ori-linkage.step')
asm.export(p)
solids=cq.importers.importStep(p).solids().vals()
assert len(solids)==len(parts) and all(q.isValid() for q in solids)
print('Exposed core',len(solids),'valid solids')
