from pathlib import Path
from PIL import Image,ImageOps
from subprocess import run
import concurrent.futures
d=Path("build/qa"); d.mkdir(exist_ok=True)
def qa(w):
    target=str(d/f'{w}')
    run(['pdftoppm','-scale-to',str(w),'-png','watch/Prototype-guide.pdf',target],check=True)
    sheet=Image.new('RGB',(6*192,3*192),'#e9e5dc')
    frames=[Image.open(str(p)) for p in sorted(d.glob(f'{w}-*.png'))]
    for f in ('open','closed','dusk','mechanism','detail','height-study'):
        p=Image.open(f'watch/{f}.png')
        frames.append(p.resize((w,round(w*p.height/p.width)),Image.Resampling.LANCZOS))
    for f in ('lift','linkage'):
        for i in [1,61,190]:
            p=Image.open(f'build/{"frames" if f=="lift" else "inside"}/{i:04}.png')
            frames.append(p.resize((w,w),Image.Resampling.LANCZOS))
    for j,p in enumerate(frames):
        s=ImageOps.contain(p,(188,188))
        sheet.paste(s,(192*(j%6)+2,(j//6)*192+(192-s.height)//2))
    sheet.save(target+'.jpg',quality=90)
with concurrent.futures.ThreadPoolExecutor(4) as pool:list(pool.map(qa,[360,390,430,768,1024,1280]))
