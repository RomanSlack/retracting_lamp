from pathlib import Path
for p in Path('design').glob('*.py'):
 if p.stem=='link_test':continue
 s=Path('rev-E/design',p.name).read_text()
 if p.stem in ['loads','link_test']:continue
 if p.stem=='model':
    s=s.replace("""                arm=cq.Workplane('XZ',origin=(35,yc,0)).slot2D(75.2,5.2).extrude(1,both=True)
                drive=tier==0 and down==0""","""                drive=tier==0 and down==0
                width=6 if drive else 5.2
                arm=cq.Workplane('XZ',origin=(35,yc,0)).slot2D(70+width,width).extrude(1,both=True)""")
    s=s.replace('geometry(OPEN)[1]+.075','geometry(OPEN)[1]+.125').replace('+3.15,3.15','+3.25,3.25')
    s=s.replace("inner+.1),side*26.9","inner+.02),side*26.98").replace("17.5 if tier==pos==0 else (20.9 if inner==23 else 23.1)","17.58 if tier==pos==0 else (20.98 if inner==23 else 23.18)").replace('(19.7*side,20.9*side)','(19.62*side,20.98*side)').replace('2.45,-17.5,17.5','2.45,-17.58,17.58')
 if p.stem=='shop':
    s=s.replace('Four Ø3.04 bores','6 wide. Four Ø3.04 bores').replace('4.6,3.8','4.6,3.96').replace('4.6,1.6','4.6,1.76').replace("5,35,'pin_", "5,35.16,'pin_").replace('5,46.2','5,46.36').replace('5,41.8','5,41.96').replace('4.7,1.2','4.7,1.36').replace('4.9,35,','4.9,35.16,')
    s=s.replace("f'POM ID3.10 OD", "('6061-T6' if length>30 else 'POM')+f' ID3.10 OD")
    s=s.replace('Steel Ø3 × grip','17-4 PH Ø3 × grip')
 if p.stem=='bench':
    s=s.replace("    if name.startswith(('pin_',","    if 'inner' in name or name=='crank_spacer':return 2.70\n    if name.startswith(('pin_'")
 if p.stem=='check':s=s.replace('h*w/L-5.2','h*w/L-5.6')
 if p.stem=='viewer':s=s.replace('r=1.575','r=1.625').replace('+.075','+.125')
 if p.stem=='tolerance':
    s=s.replace("gap=np.minimum(gap,sep-5.23)","gap=np.minimum(gap,sep-(5.63 if n==5 and j==k==0 else 5.23))")
 p.write_text(s)
