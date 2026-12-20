import csv,zipfile,trimesh
from pathlib import Path
from decimal import Decimal
base=Path('Ori-G')
downloads=Path('watch/downloads')
downloads.mkdir(exist_ok=True)
rows=list(csv.reader((base/'shopping.csv').open()))[1:]
assert sum(Decimal(r[3] or 0) for r in rows if r[0]!='Alternates')==Decimal('174.84')
assert len(list((base/'print').glob('*stl')))==11
with (base/'study'/'mesh.txt').open('w') as out:
 for f in sorted((base/'print').glob('*stl')):
    t=trimesh.load(f)
    assert t.is_volume and t.is_watertight
    print(f.name,'watertight', t.extents.round(3),file=out)
fit=list(csv.reader((base/'study/fit.csv').open()))[1:]
assert len(fit)==56 and all(float(r[1])<1e-4 for r in fit)
files=[p for p in base.rglob('*') if p.is_file() and '__pycache__' not in str(p)]
def package(target,assets):
 with zipfile.ZipFile(downloads/target,'w',compression=zipfile.ZIP_DEFLATED) as z:
    for p in assets:
        if p==base/'README.md':
            z.writestr('README.md',p.read_text().replace('../watch/', 'watch/'))
        elif p==Path('watch/START-HERE.md'):
            z.writestr(str(p),p.read_text().replace('../Ori-G/', '../').replace('downloads/', '../'))
        elif p.parent==downloads:
            z.write(p,p.name)
        elif p.name=='font-license.txt':
            z.write(p,'design/font-license.txt')
        else:
            z.write(p,str(p.relative_to(base) if p.is_relative_to(base) else p))
 with zipfile.ZipFile(downloads/target) as z:assert z.testzip() is None
 print(target,len(assets),(downloads/target).stat().st_size)
package('Ori-G-first-print.zip',[base/'print/guide-6.stl',base/'print/guide-7.stl',base/'FIRST-PRINT.md'])
package('Ori-G-80.zip',files+[downloads/'Ori-G-first-print.zip',Path('watch/START-HERE.md'),Path('watch/Ori-G-shopping.html'),*Path('watch/prototype-G').glob('*.png'),Path('archive/design/font-license.txt')])
