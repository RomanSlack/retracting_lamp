from pathlib import Path
for p in Path('design').glob('*.py'):
 s=Path('rev-D/design',p.name).read_text()
 s=s.replace('Rev D','Rev E')
 if p.stem=='motion':
    s=s.replace('R=22.','R=20.').replace('(-123.,37.)','(-126.,37.)').replace('/6\n','/5\n').replace('jac=6*w','jac=5*w')
 if p.stem=='model':
    s=s.replace('(-129,-117)','(-132,-120)').replace('39,-123,side','39,-126,side').replace('range(6)','range(5)').replace('tier in (0,6)','tier in (0,5)').replace('pin_6_1','pin_5_1')
    s=s.replace('(-22,-5)','(-23,39)').replace('box(80,4,9 if top else 15,0,yc','box(82,4,9 if top else 15,1,yc')
    s=s.replace('box(14,6,24,45,7,5)','box(14,6,26,45,7,5)').replace('(18,24.5)','(20.3,26.8)').replace('12.7,42,1.1,13.25','12.7,42,1.1,17.2')
    s=s.replace('sw=box(6.5,5.8,12.7,42,1.1,17.2)','sw=box(6.5,5.8,12.7,42,1.1,17.2)')
 if p.stem=='shop':
    s=s.replace('pin_6_1','pin_5_1').replace('22,\'Plain arm','18,\'Plain arm').replace('32,\'Short','26,\'Short').replace('32,\'Joint','26,\'Joint').replace("36,'Pivot screw'","30,'Pivot screw'").replace(' × 80 aluminium',' × 82 aluminium').replace('14 × 24 aluminium','14 × 26 aluminium')
 if p.stem in ['check','bench','loads']:
    s=s.replace('6*w','5*w').replace('6*geometry','5*geometry')
 if p.stem=='loads':
    s=s.replace('16 internal','13 internal').replace('72 g','60 g').replace('24 bar','20 bar').replace('.072*9.81/24','.060*9.81/20').replace('12*bar','10*bar').replace('13,3','11,3').replace('39','33').replace('38','32').replace('6*h','5*h').replace('range(12)','range(10)').replace('range(6)','range(5)').replace('[:12','[:10').replace('[12,','[10,').replace(']*6',']*5').replace('11,12,','9,10,').replace('10,12,','8,10,').replace('sign=-1 if j<0 else -1','sign=-1').replace('Use the non-sliding solution on each end to initialise the active flank.','In this opening case both rails push down on the sliding pins.')
 if p.stem=='viewer':s=s.replace('(80,base','(82,base')
 p.write_text(s)
