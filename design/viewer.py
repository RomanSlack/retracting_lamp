from pathlib import Path
from io import StringIO
import json,base64,ezdxf
from motion import geometry,PRESS
def data(p):
    return base64.b64encode(Path(p).read_bytes()).decode()
d=ezdxf.new('R2013',units=4);m=d.modelspace()
left=51.123456789
right=5+geometry(PRESS)[1]+.4
r=1.625
for base,z,h in [(0,11,15),(20,11,15),(40,4,9),(54,4,9)]:
    y=z+base
    m.add_lwpolyline([(0,base),(82,base),(82,base+h),(0,base+h)],close=True)
    m.add_circle((5,y),1.525)
    m.add_lwpolyline([(left,y-r,0),(right,y-r,1),(right,y+r,0),(left,y+r,1)],format='xyb',close=True)
buf=StringIO()
d.write(buf)
pattern=buf.getvalue().replace(str(left),'LEFT_SLOT_CENTER')
assert pattern.count('LEFT_SLOT_CENTER')==8
for p in range(40,101):
    x=5+geometry(2.96*p)[1]+.125
    doc=ezdxf.read(StringIO(pattern.replace('LEFT_SLOT_CENTER',str(x))))
    assert len(doc.modelspace())==12 and not doc.audit().errors and right>x
frames={str(p):'data:image/jpeg;base64,'+data(f'build/roomF/{p}.jpg') for p in [0,*range(40,101)]}
src=Path('design/viewer.html').read_text().replace('__FRAMES__',json.dumps(frames)).replace('__DXF__',json.dumps(pattern))
for font in ['Sans','Serif']:src=src.replace('__'+font.upper()+'__',data('build/'+font+'.woff2'))
src+='\n<!-- Fonts\n'+Path('design/font-license.txt').read_text().replace('--','- -')+'\n-->'
Path('watch/Ori-height-F.html').write_text(src)
