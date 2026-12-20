import json,zipfile,sys
from pathlib import Path
from lxml import etree as et
from xml.sax.saxutils import quoteattr
file=Path('outputs/ori-f-80/Ori-F-BOM.xlsx')
links=json.loads(Path('build/book/links.json').read_text())
def rels():
 data='<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">'
 for i,(cell,url) in enumerate(links):
    assert url.startswith('https:')
    data+=f'<Relationship Id="rId{i+1}" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink" Target={quoteattr(url)} TargetMode="External"/>'
 return data+'</Relationships>'
r='http://schemas.openxmlformats.org/officeDocument/2006/relationships'
with zipfile.ZipFile(file) as z: content={p:z.read(p) for p in z.namelist()}
name='xl/worksheets/sheet1.xml'
xml=content[name].decode()
assert '<x:hyperlinks' not in xml
tags='<x:hyperlinks xmlns:r="'+r+'">'+''.join(f'<x:hyperlink ref="{cell}" r:id="rId{i+1}"/>' for i,(cell,url) in enumerate(links))+'</x:hyperlinks>'
xml=xml.replace('ySplit="8" topLeftCell="A9" activePane="bottomLeft"','ySplit="8" xSplit="3" topLeftCell="D9" activePane="bottomRight"')
pos=min(xml.index(t) for t in ['<x:printOptions','<x:pageMargins','<x:pageSetup','<x:drawing','</x:worksheet>'] if t in xml)
content[name]=(xml[:pos]+tags+xml[pos:]).encode()
content['xl/worksheets/_rels/sheet1.xml.rels']=rels().encode()
with zipfile.ZipFile(file,'w',zipfile.ZIP_DEFLATED) as z:
 for p,v in content.items():z.writestr(p,v)
