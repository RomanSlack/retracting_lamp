# Ori 360  /  Rev B

A press-to-release tabletop lantern. Dimensions are in millimetres. The raised cap is 360 above the table. The 360 × 124 × 66 case includes the feet. Brass marks the centre of the 110 square cap.

## Open first

- Watch the 10-second cycle in [lift.mp4](watch/lift.mp4). [linkage.mp4](watch/linkage.mp4) shows the same movement with the shade and case removed.
- The [six-sheet guide](watch/Prototype-guide.pdf) ends with a full-size paper test. Print page 6 on A4 landscape at actual size. Measure the 100 mm line.
- [Raised assembly](cad/Ori-open.step), [folded assembly](cad/Ori-closed.step), [bare lift](cad/Ori-linkage.step) and [animated Blender scene](cad/Ori-motion.blend). STEP snapshots carry named solids. Use the Python sources to edit the geometry. Blender uses a 0.1 m scene unit and a 30 fps timeline. Scrub frames 1, 28 and 180 to see closed, pressed and open positions.
- [DXF profiles](cad/profiles) are nominal millimetre sections for trial fitting. No cutter compensation or fit allowance beyond drawn dimensions. The cap profile excludes its dot recess. The tray profile excludes countersinks. See sheet 2.
- [Parts](cad/parts.csv) records local extents and volume. Finish colours identify groups. Both link colours represent light aluminium stock. [Travel](cad/travel.csv) samples the analytical model every 0.1 mm. [Checks](cad/verification.txt) lists the discrete rigid-solid tests.

## Prototype boundary

The two banks share all four end axles. The left lower axle rotates both rising links. The right axle rolls or slides in the rails. The spring and damper must act on the driven shaft. One spring leg reacts against the tray, the other against the shaft hub. A positive drive coupling, spring leg retainers, pivot retainers, guides, attachment details, hard stops with impact pads and guards need engineering before spring loading. Never test with exposed spring or scissor hazards.

Names containing 'space' reserve room for vendor hardware. The sleeve marked spring_space represents coil clearance. Apply the correct loaded dimensions from a supplier. The push latch and striker are separate bounding shapes, with contact at the pressed limit. Their internal catch motion and engagement are unresolved. The conceptual Ø19 damper space does not accept the Ø20 comparison unit without revision. Specify damping from the slow-speed torque curve. The visual fade is an illustration. Light output, heat and shade transmission have not been measured.

The nominal shade has a 0.23 radial offset for CAD visibility. Its four ideal surfaces would need flexible gussets because the perimeter changes. Trial a lighting-rated bellows or independent pleated faces with flexible corners. Confirm fold thickness, drag and thermal clearance with samples. The model assumes an effective moving load of 120 g, including the cap, rails, upper hardware and the height-weighted moving fractions of the links and shade. A 0.20 N increase in resistance consumes nearly all calculated margin. Use a hand-driven mock-up to measure drag and rocking at full height. Stability, entrapment, release speed, endurance, dimming and fault protection remain open tests.

## Rebuild from the project root

Tested with Python 3.12, CadQuery 2.8.0, ReportLab 4.4.9, Blender 5.3.1 with OptiX and FFmpeg. The guide uses system Lato and Liberation Serif fonts. Rendering needs a Blender-compatible GPU or a change to the Cycles device in design/studio.py. Use an empty build directory for new geometry because film.sh resumes saved frames.

```bash
mkdir -p cad/profiles build watch output/pdf
uv venv --python 3.12 .venv
uv pip install cadquery==2.8.0 reportlab==4.4.9
.venv/bin/python design/model.py
.venv/bin/python design/core.py
.venv/bin/python design/check.py > cad/verification.txt
blender -b -P design/studio.py -- stills
bash design/film.sh
.venv/bin/python design/guide.py
```

Edit design/motion.py for the kinematics and design/model.py for the fit. The rail dimensions, manufacturing details, drawing text and animation timing describe this specific revision. Recheck them after any geometry change.
