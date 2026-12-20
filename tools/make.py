import csv,json,base64
from pathlib import Path
s=Path('tools/sheet.html').read_text().replace('ITEMS',json.dumps(list(csv.reader(open('Ori-G/shopping.csv')))[1:]))
for font in ['Serif','Sans']:
 s=s.replace(font.upper()+'FONT',base64.b64encode(Path('archive/build/'+font+'.woff2').read_bytes()).decode())
Path('watch/Ori-G-shopping.html').write_text(s)
