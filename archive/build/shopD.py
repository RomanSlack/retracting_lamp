from pathlib import Path
p=Path('design/shop.py')
s=Path('rev-C/design/shop.py').read_text().replace('Rev C','Rev D')
s=s.replace('Four Ø3.04 holes. Extra hole 14 from pivot','Four Ø3.04 bores. At 14 add Ø4.20 counterbore 0.80 deep on outboard face. Flip one part')
s=s[:s.index("        (32,'Short")] + """        (32,'Short pivot barrel','Steel Ø3 × grip 4.36, head Ø4.70 × 0.80, tap M1.6 × 0.35','knee_pin'),
        (4,'Rail pivot barrel','Steel Ø3 × grip 62.20, head Ø4.70 × 0.80, tap M1.6 × 0.35','rail_pin'),
        (37,'Pivot screw','M1.6 × 0.35, 2.50 under head, slotted head Ø4.70 × 0.80. Custom','pin_screw'),
        (32,'Joint washer','POM OD4.7 ID3.10 × 0.20 between links','cross_1_1_shim'),
        (1,'Drive barrel','Steel Ø3 × grip 44.60, head Ø4 × 0.60, tap M1.6 × 0.35','drive_pin'),
        (1,'Drive screw','M1.6 × 0.35, 2.50 under head, slotted head Ø4 × 0.60. Custom','drive_screw'),
        (1,'Moving eye barrel','Steel Ø3 × grip 39.40, head Ø4.70 × 0.80, tap M1.6 × 0.35','pull_pin'),
        (1,'Cable saddle','6061-T6 with two Ø3.3 clearances. Fit to cord sample','base_cord_lower'),
        (1,'Cable cap','6061-T6 with two M3 × 0.5 through taps. Fit to cord sample','base_cord_upper'),
        (2,'Saddle screws','M3 × 20 flat head 90 degrees, max Ø6.0',''),
""" +s[s.index("        (1,'Rear"):]
s=s.replace('Ø6 × 53.2,','6061-T6 Ø6 × 53.2,').replace("45.6 nominal,","45.6 nominal, aluminium").replace("'2 aluminium,","'2 aluminium,").replace('cable clamp and grommet','grommet').replace('Bonding method for pin retention','Qualified screw locking method').replace('==26','==28')
p.write_text(s)
