"""Dense collision check. Run one process per chosen worker index."""
from check import check,cache
from model import *
import hashlib
index,total=map(int,sys.argv[1:])
key=hashlib.sha256(b''.join((Path(__file__).parent/f).read_bytes() for f in ['check.py','motion.py','model.py','sweep.py'])).hexdigest()[:12]
directory=build/f'poses-{RISE_PERCENT}-{key}'
directory.mkdir(exist_ok=True)
print(directory,flush=True)
case();gear();fixings()
def run(x):
    p=directory/f'{x:.7f}.json'
    if x!=PRESS and p.exists():return
    count=check(x)
    tmp=p.with_suffix(f'.{index}.tmp')
    tmp.write_text(json.dumps(dict(rise=x,overlaps=count)))
    tmp.replace(p)
    assert not count
# Populate the constant-pair cache in every process at maximum press.
run(PRESS)
poses=[-1.5,-1.25,-1.,-.75,-.5,-.25,0.,.25,.5,1.,1.5,2.,3.,4.,5.,6.,*tuple(OPEN*i/160 for i in range(1,161))]
for x in poses[index::total]:run(x)
