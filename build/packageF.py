from pathlib import Path
from zipfile import ZipFile,ZIP_DEFLATED
from io import BytesIO
import re, csv
files = set()
for pat in ['README-F.md','ENGINEERING.md','DESIGN.md','cad/**/*','design/*.py','design/*.sh','design/*.txt','design/*.html','quotes/*','watch/prototype-F/*','watch/Ori-F-build.pdf','watch/Ori-height-F.html','outputs/ori-f-80/Ori-F-BOM.xlsx','build/roomF/*.jpg','build/parts.json','build/*.woff2']:
 files.update(p for p in Path().glob(pat) if p.is_file() and not p.name.startswith('.'))
for f in ['README-F.md','ENGINEERING.md']:
 for link in re.findall(r'\]\(([^)]*)\)',Path(f).read_text()):
  if not link.startswith('https'):assert Path(link) in files,link
assert len(list(csv.DictReader(open('cad/BOM.csv'))))==73
poses=list(csv.DictReader(open('cad/rigid-sweep.csv')))
assert len(poses)==177 and all(row['overlaps']=='0' for row in poses)
out=Path('Ori-F-80.zip')
with ZipFile(out,'w',compression=ZIP_DEFLATED,compresslevel=5) as z:
 for p in sorted(files):z.write(p,'Ori-F-80/'+('README.md' if p.name=='README-F.md' else str(p)))
with ZipFile(out) as z:
 assert z.testzip() is None
 for name in z.namelist():
  if name.endswith(('.zip','.xlsx')):
   with ZipFile(BytesIO(z.read(name))) as inner:
    assert inner.testzip() is None
    print(name,len(inner.namelist()))
print(len(files),out.stat().st_size,'verified')
