from pathlib import Path
s=Path('rev-C/design/guide.py').read_text()
def rep(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
def body(title,words):
    global s
    start=s.index("'"+title+"','")+len(title)+4
    end=s.index("'",start)
    s=s[:start]+words+s[end:]
for a,b in [('rev C','rev F'),('Ori-C-build','Ori-F-build'),('Prototype C','Prototype F'),('PROTOTYPE   C','PROTOTYPE   F'),('C     /     %02d     OF     08','F     /     %02d     OF     18'),('The same base, with a shorter rise','Ori 360   /   Hand-carved cherry'),('watch/table/Ori-80.jpg','watch/prototype-F/Ori-80-F.jpg'),('full-rise/drive-C','prototype-F/drive-F'),('112 square opening leaves 1 nominal','112.6 square opening leaves 1.3 nominal'),('cy-58*k,338*k,116*k','cy-57*k,338*k,114*k'),('dim(776,216,776,448,\'116\')','dim(776,218,776,446,\'114\')'),('cx-40*k,cy+(29*sign-2)*k,80*k','cx-40*k,cy+(29*sign-2)*k,82*k'),('cx-133*k','cx-136*k'),('80*k,(9 if top else 15)*k','82*k,(9 if top else 15)*k'),('16.292666,z-1.575),20.4072*k,3.15*k,1.575*k','6.597267,z-1.625),30.03123*k,3.25*k,1.625*k'),('for j in range(6):','for j in range(5):'),('for i in range(7):','for i in range(6):'),('5.2*k,[rust,green]','(6 if j==d==0 else 5.2)*k,[rust,green]'),('12 LINKS','10 LINKS'),('for i in range(12):','for i in range(10):'),('17.26  APART','26.78  APART'),('80*mm,(9 if i else 15)*mm','82*mm,(9 if i else 15)*mm'),('56.292666*mm,py-1.575*mm,20.40722*mm,3.15*mm,1.575*mm','46.597267*mm,py-1.625*mm,30.03123*mm,3.25*mm,1.625*mm'),('Make six X pairs','Make five X pairs'),('Each bank has six','Each bank has five'),('two 22 radius','two 20 radius')]:
    rep(a,b)
rep('for row in list(csv.reader',"""for x in (-161,161):
    for y in (-34,34):
        box(cx+2*x-8.8,cy+2*y-11,17.6,22,8.8,mut,white)
        box(cx+2*x-5.6,cy+2*y-7.6,11.2,15.2,5.6,ink,ink)
for row in list(csv.reader""")
body('01    Drill from the CSV','3 steel. Use tray-drill.csv for 26 bores and tray-slots.csv for four sliding mounts. Countersink 90° on the underside. Check head size. Threads are simplified in STEP. See page 12.')
body('02    Tap the rails','Both 82 long and 4 thick. Lower height 15, tap M2 from below at X −23, 0, 23. Upper height 9, tap from top at X −23, 39. Middle of thickness. Aim for 5 effective engagement. See page 11.')
body('03    Match all four slots','Slot width 3.25, ends R1.625. X centres +8.222 and +35.003. Pivot X −35. Left edge X −40. Centreline 11 above lower rail bottom or 4 above upper rail bottom. Use the exact STEP.')
body('Retain the pivots','Use 4.36 grip shoulder barrels with M1.6 screws. The link and shim stack measures 4.20. Check endplay and pivot freedom after tightening. Qualify screw locking on samples, keeping all compound out of running fits.')
body('Fit the end axles','Use 62.20 grip barrels. Rails at Y ±29. Inside sleeves at lower left, lower right, upper left and upper right are 35.16, 46.36, 46.36 and 41.96. Outer bushes are 3.96, 1.76, 1.76 and 3.96 respectively per side. Fit to the measured gap.')
rep('Henkel  /  cylindrical retaining compound reference','Henkel  /  222 for small screws, subject to bench trial')
rep('loctite-648/BP000000450730.html','loctite-222/BP000340/variation/231125.html')
body('Assemble without preload','Crank plates at Y ±18.6. Counterbores face outwards. At radius 14 fit the 44.60 grip drive barrel with the recessed screw. Place 1.36 shims between each crank and arm at both axes. On the 20 radius fit the eyes on the 37.60 grip barrel. Dry cycle and confirm each drive head remains clear of the next arm.')
body('Rear support and eye stack','Anchor ears at Y ±21. Tap M3 at X −132 and −120 from below. Rear pin X −126, Z37. Fit two locknuts. Spring at Y −9, damper at +9. Fit a 5.35 sleeve, 6 eye, 11.8 sleeve, 6 eye, 5.35 sleeve. Add 0.5 each side at the rear.')
body('Order against a measured load curve','Use spring-RFQ.txt. The design calls for 54.48 N at 97.50 between eye centres and 38.18 N at 81.98. Candidate damper travel is 75 to 100. Remove external coils. Measure eye widths, body ends and travel before machining.')
body('Tune before fitting the wood','The simple model predicts 3.14 s at 145 g effective load with 0.36 N total drag. The target damper slope is 3.8 N per mm/s. Look for 16 to 22 N at 4.3 to 5.8 mm/s. The sample has no verified curve here. Measure both directions. See page 14.')
rep('The Ø5 sleeve moves only 0.027','The Ø5 sleeve moves only 0.039')
rep('the free end at Z16','the free end at Z16 and hole centres Z20.3 and 26.8')
rep('Only cut the ash after the rig passes','Dry-fit the wood after the rig passes')
body('Case and service access','Use case_before_carving.step for the shop. Cherry spans Z2 to Z66. Mill a 339 × 117 rebate to Z5, R6. Pocket 308 × 112.8 to Z58, R12. Cut a 112.6 square opening R5.3. Check the rear lead passage. Leave hand work until the lift passes. See pages 12 and 13.')
body('Fit the cap through the opening','Fit the 5 mm backed core with M2 × 10 screws. Use a 1 mm face and Ø6 × 1.1 brass dot. Check 1.3 clearance around it. Test flush at room conditions. Disconnect the cord and release six underside wood screws to lift the case over the aligned cap.')
rep('The estimate assumes 145 g and 0.36 N. About 0.76 N more drag could stall the model. Measure again with the bellows.','Use bench-record.csv before adding the spring. Check the full travel again after fitting the shade.')
rep('211 solids per STEP. The 33 rigid poses and the shade endpoint checks use nominal geometry.','237 solids per STEP. The rigid sweep and shade endpoint checks use nominal geometry.')
rep('The two','The two') if 'The two' in s else None
rep('text(36,56,\'Use the offline table viewer to try the proportions. The parts in cad/ match 80% travel.\'','text(36,56,\'Build the paper model on page 8 first. Use pages 9 to 12 for the shop and pages 16 to 18 for hand carving.\'')
rep('c.save()\nshutil.copyfile',"""exec(open('design/plates.py').read())
c.save()
shutil.copyfile""")
Path('design/guide.py').write_text(s)
