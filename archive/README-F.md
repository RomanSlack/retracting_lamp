# Ori 360, revision F

The approved lamp has a **360 × 124 × 64 mm wooden body** on 2 mm feet. The cap lifts **236.8 mm**. At full extension this build measures 300.8 mm from wood bottom to cap top and 302.8 mm above the table. Closed height is 66 mm. These dimensions are nominal at the fitting condition.

Open the [offline tabletop viewer](watch/Ori-height-F.html), [tabletop animation](watch/prototype-F/table-F.mp4) or [exposed lift](watch/prototype-F/linkage-F.mp4). The preview uses a constant camera and the same table at every height. Colours identify parts in the mechanism views. Both colours of link are aluminium.

## First purchase

1. Open the [18-page build guide](watch/Ori-F-build.pdf). Try the full-scale paper mechanism on page 8. This model stays unpowered.
2. Use the [five-piece trial quote](quotes/01-Pivot-sample.zip) with a precision shop. It includes one plain arm, one drive arm, one barrel, one washer and one screw. Compare [assembled](cad/Sample-assembled.step) and [exploded](cad/Sample-exploded.step) views. See [parts in order](watch/prototype-F/pivot-F2.png). Confirm fit, repeatable low friction and retention before ordering the other joints.
3. Use the [purchasing workbook](outputs/ori-f-80/Ori-F-BOM.xlsx) for quantities and quotes. The BOM tab includes optional spares. Prices are empty. Enter zero for a part on hand. The Bench tab compares measured hand lift with the test target. Files in quotes/ contain nominal installed quantities. Credit acceptable samples against the order.
4. Get actual samples of the latch, switch, damper, spring and shade before machining their final mounts. Assemble the tray without preload. Read [test notes and limitations](ENGINEERING.md) before attempting a loaded trial.
5. Use the [uncarved wood STEP](cad/parts/case_before_carving.step) for milling. Use [the finished shell](cad/parts/case_cherry.step) for appearance. Print pages 16 and 17 on Letter or page 18 on A3 at actual size. Check the 100 mm scale and the full 360 × 64 outline. See [the depth list](cad/carving.csv) and [transfer DXF](cad/hand-transfer.dxf). Transfer the outlines and dots only.

## Material and finish

Request one clear, straight-grain, quartersawn American black cherry heartwood section in 12/4 kiln-dried stock. Confirm a minimum clear 420 × 145 × 70 mm **actual** block after rough flattening, plus test scraps. Ask for matching 1 mm cherry face and balancing veneer, preferably three 130 mm squares including one spare. Use a 4 mm birch plywood cap core. Confirm the final 6 mm total after glue and finishing. Seal and condition both faces. The hand carving is confined to the solid body.

Try clear matte Osmo Polyx-Oil Original 3062 on offcuts under daylight and warm light. Keep the sample next to the project as cherry changes colour with age. Do not use a render as an exact colour standard. Follow the current product label and fire precautions for oily waste. See [stock dimensions](https://www.woodworkerssource.com/shop/product/che124.html), [cherry characteristics](https://www.wood-database.com/black-cherry/) and [finish instructions](https://osmocolorusa.com/wp-content/uploads/2021/05/PI-DIY_PolyxOilOriginal.pdf).

## CAD and separate supplier routes

- [Raised assembly](cad/Ori-open.step), [folded assembly](cad/Ori-closed.step), [linkage](cad/Ori-linkage.step), [animated table](cad/Ori-table.blend) and [animated mechanism scene](cad/Ori-motion.blend). The STEP bodies are placed solids. Change the lift in the generator. The Blender files carry animation.
- [CNC quote](quotes/02-PCBWay-or-JLCCNC.zip) includes STEP files and dimensioned pages. Send the same RFQ to either CNC supplier for review. Ask about inspection after finishing, miniature hardware and POM shims. See [PCBWay drawings](https://www.pcbway.com/helpcenter/quality_control_for_cnc_machining/Why_do_tighter_tolerances_need_to_be_specified_within_a_2D_drawing_.html) and [JLCCNC guidance](https://jlccnc.com/help/article/cnc-machining-design-guideline).
- [Optional OSH Cut tray blank](quotes/03-OSH-Cut-tray-blank.zip) requires secondary machining. Choose this or the complete CNC tray. Check [A1008 stock thickness](https://www.oshcut.com/materialdetails/steel-a1008-cr) against the finished thickness requirement. The [woodshop package](quotes/04-Woodshop.zip) leaves the carving to the maker.
- Shop quantities and STEP stems are in [BOM.csv](cad/BOM.csv). Profiles omit transverse taps, counterbores and countersinks. Follow the STEP, detail drawings, [round holes](cad/tray-drill.csv) and [four sliding mounts](cad/tray-slots.csv) together.

## Generate a different stop

The viewer exports four rail profiles in millimetres. Each physical build has one open stop. The 80% guide, samples and quote packets stay fixed. For another whole percentage from 40 to 100 run these commands in the extracted folder.

```sh
uv venv --python 3.12 .venv
uv pip install cadquery==2.8.0 ezdxf==1.4.5
.venv/bin/python design/variant.py 75
```

The example replaces variants/75pct/cad. Read its verification.txt and the local BOM. Above 85%, the catch posts would obstruct the lower slider. The generator omits them and their two tray holes. It creates a separate flange with two integral supports and tapped bosses. Fit this flange before installing upper axles. Price and test that variant separately. Use a single revision and percentage throughout.

All advertised force, time and light values are estimates. No supplier has approved these files and no physical prototype has been tested.
