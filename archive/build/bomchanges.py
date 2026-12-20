from pathlib import Path
p=Path('design/shop.py')
s=p.read_text().replace('6061-T6. 6 wide','6061-T6. 6 wide').replace('17-4 PH Ø','17-4 PH H900 Ø').replace('4 birch ply plus 1 matching back veneer. Finished 110 square and 5 thick','4 birch ply. Buy 150 square. Bond back veneer from item 57 for 5 finished thickness').replace("1,'Cap face','1 mm black cherry. Match grain and balance with back veneer under ply'","2,'Cap veneers','Two 130 square oversize pieces. One matching 1 mm cherry veneer per side of ply'").replace("Quartersawn American black cherry. 360 × 124 × 64 finished. Pocket from below. Hand carve after dry fit","12/4 quartered black cherry. Require 420 × 145 × 70 clear plus scraps. Finish 360 × 124 × 64")
s=s.replace('2-core 24 AWG lead, grommet to actual jacket','verify plug and cable rating').replace('Power set','USB power supply').replace('Protection set','Inline fuse set').replace('500 mA fast DC inline fuse and normally closed independent thermal switch rated for DC load. Select trip below lowest material limit with test margin','500 mA fast DC fuse with holder. Verify inrush and fault response').replace('Wiring kit','Internal wire').replace('24 AWG stranded copper, insulating boots, clips, heat shrink, thermal interface tape','1 m each red and black 24 AWG flexible stranded copper for prototype routing')
s=s.replace("""(1,'Workshop supplies','Qualified screw locking method, veneer glue, paper trial film, fixtures and transparent test enclosure','')""","""(1,'Screw locking sample','LOCTITE 222 or supplier alternative. Trial on M1.6 before use. Keep off plastics and moving interfaces','https://next.henkel-adhesives.com/us/en/products/industrial-adhesives/central-pdp.html/loctite-222/BP000340/variation/231125.html'),
        (1,'Thermal cutoff','Independent NC device rated for DC and load. Set from measured hot spots and lowest material limit. Verify fault response',''),
        (1,'USB-A cable','5 V two-core flexible power lead. 24 AWG, trial Ø3.70 jacket. Fit relief and length to sample',''),
        (1,'Grommet','Insulating soft sleeve, size to jacket. Trial bore Ø6.20 through 5.60 wall. Fit before finishing rear face',''),
        (1,'Service connector','Polarized locking two-way pair with matching contacts in left bay. Rate for supply and lead gauge',''),
        (1,'Insulation and clips','Assortment of insulated boots, heat shrink and low-profile clips. Check swept clearance',''),
        (1,'Thermal tape','Electrical insulating thermal adhesive sized for two 75 × 8 LED strips. Verify bond and ratings',''),
        (1,'Wood finish','Test Osmo Polyx-Oil Original 3062 clear matt on matching heartwood. Small sample before buying a tin','https://osmocolorusa.com/wp-content/uploads/2021/05/PI-DIY_PolyxOilOriginal.pdf'),
        (1,'Veneer adhesive','Small container of veneer adhesive suitable for cherry over birch. Allow for glue film in final thickness',''),
        (1,'Joint lubricant sample','Test a compatible low-drag lubricant with all bearing and shade materials. Measure static friction and migration',''),
        (1,'Shade test film','One 92 × 397.4 strip for unpowered paper folding trial plus offcuts. Never energize a paper mock-up',''),
        (1,'Fixture and containment','Provide independent spring restraint, cap stop and protective enclosure. Engineer and qualify before preload',''),
        (1,'Mounting supplies','Sample-rated adhesive for brass insert and supplier-specified flexible shade bonds. Confirm cured stack height','')""")
p.write_text(s)
