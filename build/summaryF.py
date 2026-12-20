from PIL import Image,ImageOps
from pathlib import Path
for index,widths in enumerate(((360,390,430),(768,1024),(1280,1536))):
 canvas=Image.new('RGB',(1260,830 if not index else 650),'#fff')
 for i,w in enumerate(widths):
    im=Image.open(f'build/qaF/ui{w}.jpg')
    a=ImageOps.contain(im,(canvas.width//len(widths)-8,canvas.height))
    canvas.paste(a,(i*canvas.width//len(widths),0))
 canvas.save(f'build/qaF/web{index}.jpg',quality=94)
