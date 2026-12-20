# Ori F at 80% lift

These are prototype decisions and digital checks. Use the guide for assembly and dimensions. Record actual measurements in the workbook before releasing a full set of parts.

## Pass 1 • Lift and joints

The earlier six-stage design had a negative predicted opening reserve near collapse. The revised mechanism uses two banks of five crossed pairs, each with a 70 mm span between end bores. With the earlier and revised spring geometries respectively, minimum reserve at a friction coefficient of 0.10 changed from −0.261 N to +0.537 N. Stage count and drive geometry both changed. See [earlier model](cad/six-stage-reference.csv) and [current model](cad/bearing-loads.csv).

The planar calculation splits loads equally between banks. It assumes 145 g equivalent moving mass, 0.20 N of other resistance and 95% spring force. At 0.15 friction the reserve drops to 0.043 N. At 0.20 the model stalls. Static breakaway, misalignment and washer drag can use up this margin. A separate [timing model](cad/sensitivity.csv) gives 3.14 s at nominal spring force with 0.36 N lumped drag and assumed viscous damping. Measure breakaway first, then tune the damper on the assembled lamp.

Recessing the pull hardware cleared a knee during mid travel. Make the joint sample first. Check these dimensions after finishing, in mm.

- Measure barrel diameter 2.995 to 3.000 and bore 3.040 to 3.055 for 0.040 to 0.060 diametral clearance.
- Short grip 4.36 ±0.02 minus two links at 2.00 ±0.02 and one 0.20 ±0.02 washer leaves 0.08 to 0.24 axial clearance. Confirm the screw seats on the barrel without clamping the arms.
- Match sleeves to the assembled rails for 0.10 to 0.25 free play. Check both rails for parallelism and test the paired banks by hand throughout travel.

The [bore simulation](cad/bore-study.csv) screened 20,000 independent banks per tolerance set at four positions. At maximum press, 657 banks fell below the 0.15 mm web gap threshold with ±0.05 mm on pitch and both midpoint coordinates. With pitch ±0.02 and midpoint ±0.01 along and across the arm, zero fell below the threshold and the first percentile gap was 1.380 mm. This assumes independent uniform errors, rigid links, zero pin float and no second bank or shared cap. Ask the machinist for measured first articles. These counts cannot predict production yield.

## Pass 2 • Loaded arm and wooden enclosure

Widening just the two drive arms from 5.2 to 6.0 mm reduced calculated peak stress at full press from 81.6 to 50.3 MPa. The [mesh study](cad/link-stress.csv) uses planar constant-strain triangles, 69 GPa modulus, Poisson ratio 0.33, a reduced section at the counterbore, distributed pin loads and 105% static spring force. The finer 6 mm case has 144,722 elements. Out-of-plane bending, local contact, fatigue, impact and screw preload need further checks.

Set grain along the 360 mm length. Orient the radial direction across the case. Locate the 338 × 114 mm tray with two datum screws and allow the four outer screws to slide. Fit the balanced veneer cap at the expected indoor moisture content. Using [USDA Table 13–5](https://research.fs.usda.gov/download/treesearch/37419.pdf#page=16), the [movement model](cad/case-fit.csv) uses 0.00126 radial and 0.00248 tangential change per percentage point of wood moisture.

- At the 9% reference, target a finished opening of 112.6 ±0.1 mm and cap width 110 ±0.1 mm. At 6% moisture, worst one-sided clearance is 0.487 mm including 0.5 mm offset. From 6% to 12% expect up to 0.454 mm change each way in flushness. Verify on the actual block before setting latch depth.
- The [103 hand cuts](cad/carving.csv) leave a minimum ridge of 2.15 mm. The deepest target is 1.266 mm. Limit cuts to 1.40 mm. The wall estimate at 6% is 3.98 mm after allowances. Practise on the same grain and check depth before touching the case.

## Scope of verification

The [STEP check](cad/verification.txt) re-imported 237 solids in each endpoint and 39 individual parts. The [denser sweep](cad/rigid-sweep.csv) found no rigid overlap larger than 0.00001 cubic mm at 177 sampled positions including the 1.8 mm press. This leaves positions between samples unchecked. The flexible shade was checked at its endpoints only. See [export checks](cad/export-checks.txt) for the sample joint, BOM and viewer.

Keep the first assembly unpowered and spring-free. Verify real switch and catch travel, spring containment, joint retention, pinch guarding, damper return, shade folding, stability, wiring clearance and thermal performance on hardware. Supplier envelopes need confirmation against samples. Release the wood machining last.
