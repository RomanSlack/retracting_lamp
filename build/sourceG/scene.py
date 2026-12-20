import sys,json
sys.path.insert(0,'Ori-G')
from lift import *
import os
os.chdir("Ori-G")
o=setup()
o['case']=shell('cherry')
data={}
for name,obj in o.items():
    vv,ff=obj.tessellate(.06,.12)
    data[name]=[[v.toTuple() for v in vv],ff]
Path('../build/sourceG/mesh.json').write_text(json.dumps(data))
