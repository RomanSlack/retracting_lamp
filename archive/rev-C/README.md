# Ori 360, prototype C

Open [the tabletop viewer](../watch/Ori-height.html) in a browser. It works offline. Drag up or down on the lamp, move the slider or select a preset. Close and reopen the lamp to compare it with the box. The camera, tabletop and 360 × 124 × 64 mm wooden case stay fixed.

| Setting | Rise above case | Wood bottom to cap top | Table to cap top |
| --- | ---: | ---: | ---: |
| Closed | 0 mm | 64 mm | 66 mm |
| 80% (default) | 236.8 mm | 300.8 mm | 302.8 mm |
| 100% | 296 mm | 360 mm | 362 mm |

Rise is the displacement of the cap's top face. The 6 mm wood cap is included in the raised portion. The feet add 2 mm. The percentage selects a fixed open stop for fabrication. Each finished mechanism has one open height.

## Files for the 80% build

- [Tabletop animation](../watch/table/Ori-80.mp4) and [open view](../watch/table/Ori-80.jpg). Light output and motion are simulations.
- [Build guide](../watch/Ori-C-build.pdf) with an unpowered paper test on page 8. Print at actual size on A4 and check the scale bar.
- [Open STEP](cad/Ori-open.step), [closed STEP](cad/Ori-closed.step), [exposed linkage](cad/Ori-linkage.step) and [animated Blender scene](cad/Ori-table.blend).
- [Parts to source](cad/BOM.csv), individual solids in cad/parts, 2D outlines in cad/profiles, and tray coordinates in cad/tray-drill.csv. Use the guide for drilling, tapping and fitting.
- [Checks](cad/verification.txt) and [travel calculations](cad/travel.csv). The spring and shade sample briefs in cad cover both reference settings.
- The 100% reference has separate files in comparisons/100/cad and watch/full-rise. Keep each set of four rails together.

## Choose another rise

The viewer saves one millimetre DXF with four rail outlines, slots and pivot bores. Machine mounting holes separately. The 80% guide stays fixed. To generate a complete STEP set and associated checks for another whole percentage from 40 through 100, run from the project root with uv installed.

```sh
uv venv --python 3.12 .venv
uv pip install cadquery==2.8.0
.venv/bin/python design/variant.py 75
```

The example writes variants/75pct/cad. Repeating a percentage replaces that variant. Review its verification.txt and travel.csv before using the drawings. Tell suppliers the selected open shade span of 12 mm plus rise and the corresponding open eye spacing in travel.csv.

The viewer can be rebuilt with `.venv/bin/python design/viewer.py` from the bundled images and fonts. Rendering sources target Blender Cycles with OptiX. The guide source uses ReportLab 5.1.3, Lato and Liberation Serif on Linux and writes to output/pdf.

## Before ordering parts

This is prototype geometry. Nominal rigid interference checks omit production tolerances, deflection and some purchased part details. Sample the flexible shade and measure its folded stack and drag. Check the actual latch, switch, damper stroke and slow-speed damping against the mechanism. Establish spring containment, positive pin retention, pinch protection and cable routing before loaded trials. Bench test in a guarded fixture. Confirm cycling, stability and LED temperatures before use.
