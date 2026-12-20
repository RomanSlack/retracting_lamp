from playwright.sync_api import sync_playwright
from pathlib import Path
from zipfile import ZipFile
from xml.etree import ElementTree as et
from openpyxl import load_workbook
import csv,math,json
folder=Path('build/qaF/exports')
folder.mkdir(exist_ok=True)
rows=list(csv.reader(open('cad/BOM.csv')))[1:]
book=load_workbook('outputs/ori-f-80/Ori-F-BOM.xlsx',data_only=True)
b=book['BOM']
assert b.freeze_panes=='D9'
assert b['D5'].value=='Pending' and b['I5'].value==len(rows)
for id,group,q,part,note,ref in rows:
 i=int(id)+8
 assert b[f'B{i}'].value==int(id) and b[f'E{i}'].value==int(q)
 assert b[f'G{i}'].value==int(q)+b[f'F{i}'].value
 assert b[f'J{i}'].value==note
for cell,url in json.load(open('build/book/links.json')):assert b[cell].hyperlink.target==url
print('BOM source rows, links and quantities',len(rows),'matched')
for n in [40,80,85,86,100]:
 p=Path(f'variants/{n}pct/cad/verification.txt')
 assert 'Total rigid conflicts: 0' in p.read_text()
 print(n,[s for s in p.read_text().splitlines() if 'STEP wood' in s][0])
with sync_playwright() as a:
 browser=a.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
 p=browser.new_page(accept_downloads=True)
 p.goto(Path('watch/Ori-height-F.html').resolve().as_uri())
 for w,h in [(360,800),(390,844),(430,900),(768,1000),(1024,768),(1280,832),(1536,960)]:
    p.set_viewport_size({'width':w,'height':h})
    p.locator('nav button').nth(2).click()
    p.locator('#scene').scroll_into_view_if_needed()
    region=p.locator('#scene').bounding_box()
    x=region['x']+region['width']/2
    y=region['y']+region['height']/2
    p.mouse.move(x,y)
    p.mouse.down()
    p.mouse.move(x,y-80,steps=6)
    p.mouse.up()
    assert int(p.locator('#rise').input_value())>85
    assert 'alternate' in p.locator('#advice').inner_text()
    assert p.evaluate('document.documentElement.scrollWidth<=innerWidth')
    p.screenshot(path=f'build/qaF/alt{w}.jpg',full_page=True)
 p.evaluate('()=>{HTMLAnchorElement.prototype.click=function(){ window.qaDownload=fetch(this.href).then(r=>r.text()) }}')
 slider=p.locator('#rise')
 slider.press('Home')
 for pct in range(40,101):
    assert int(slider.input_value())==pct
    assert ('alternate' in p.locator('#advice').inner_text())==(pct>85)
    p.locator('#scene').evaluate('i=>i.decode()')
    top=float(p.locator('#topHeight').inner_text().split()[0])
    assert math.isclose(top,66+2.96*pct)
    name=folder/f'{pct}.dxf'
    if not name.exists():
        p.locator('#save').click()
        name.write_text(p.evaluate('window.qaDownload'))
    slider.press('ArrowRight')
 browser.close()
print('All 61 frame and readout tests passed')
