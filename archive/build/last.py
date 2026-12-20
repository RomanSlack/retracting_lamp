from pathlib import Path
p=Path('design/model.py')
s=p.read_text().replace('        yield 41,19.5*side,3.3','        yield 41,19.5*side,3.3\n        yield -41.5,35.5*side,3.3')
s=s.replace("        add(f'base_pillar_", """        add(f'base_backstop_{side}','black',post(3,5,58.2,-41.5,35.5*side).cut(tapped(-41.5,35.5*side,4,16)))
        add(f'base_pillar_""")
s=s.replace("            if tier:\n                for pos", """            shim=tube(2.35,-.1,.1).cut(tube(1.55,-.2,.2)).translate((0,23.1*side,0))
            add(f'cross_{tier}_{side}_shim','black',shim)
            if tier:
                for pos in range(2):add(f'pin_{tier}_{pos}_{side}_shim','black',shim)
                for pos""")
s=s.replace("    add('base_anchor_pin','steel',axle(24.1,*ANCHOR))","""    add('base_anchor_pin','steel',tube(1.5,-24.1,24.1,*ANCHOR).fuse(tube(.98,-28.6,28.6,*ANCHOR)))
    for side in (-1,1):
        a,b=sorted([side*24.1,side*27.2])
        add(f'base_locknut_{side}','steel',tube(2.4,a,b,*ANCHOR).cut(tube(1,a-1,b+1,*ANCHOR)))""")
s=s.replace("'envelope' if 'space' in name or name.startswith(('fixedeye','moving','pin','cross')) else 'nominal'","status(name)")
s=s.replace('def save():',"""def status(name):
    if name.endswith('_space') or 'oil_' in name or 'spring_' in name or name.startswith(('base_emitter','base_led','case_lead','case_gland')):return 'interface envelope'
    if 'fix_' in name or 'locknut' in name:return 'simplified fastener'
    if name.startswith(('pin','cross')) and not name.endswith(('shim','inner')) and 'bush' not in name:return 'assembled pin and collars'
    return 'nominal'
def save():""")
s=s.replace("    for state,lift in", """    for name in ('cross_1_1_shim','base_anchor_pin','crank_drivepin','crank_pullpin','crank_spacer','crank_shim_1_0','pin_0_0_bush_1','pin_0_1_bush_1','pin_0_0_inner','pin_0_1_inner','pin_6_1_inner','fixedeye_sleeve_0','fixedeye_sleeve_1','base_anchor_shim_1'):
        cq.exporters.export(parts[name][1],str(cad/'parts'/f'{name}.step'))
    for label,length in [('knee',5.96),('rail',63.8)]:
        cq.exporters.export(tube(1.5,0,length),str(cad/'parts'/f'{label}_pin.step'))
    cq.exporters.export(tube(2.35,0,.8).cut(tube(1.51,-1,2)),str(cad/'parts'/'end_collar.step'))
    for state,lift in""")
p.write_text(s)
