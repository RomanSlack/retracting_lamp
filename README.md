# Ori 360

A retractable table lamp in hand-carved black cherry. The design starts with a closed wooden box. Press the square cap and a pleated shade rises from the center, lit from below.

![Ori 360 at its 80% setting, on a wooden table beside a tea cup and books](docs/ori-g-table.jpg)

**Revision G · 80% rise · Prototype**  
[Download the CAD and workshop kit](https://github.com/RomanSlack/retracting_lamp/releases/download/ori-g-80/Ori-G-80.zip) · [Print the first two sleeves](https://github.com/RomanSlack/retracting_lamp/releases/download/ori-g-80/Ori-G-first-print.zip) · [Browse the parts list](Ori-G/shopping.csv)

## From box to lamp

The cherry case measures **360 × 124 × 64 mm**. The cap travels **236.8 mm**, or 80% of the original 296 mm stroke. The wooden base keeps its full length. Including the feet, the lamp measures 66 mm high when closed and 302.8 mm when open.

![Closed lamp with a flush square cap, brass center inlay and hand-carving pattern](docs/ori-g-closed.jpg)

## Inside the lift

Eight nested sleeves guide the cap. Each sleeve picks up the next one as it rises. A compression spring would supply the lift, and air entering the sealed shade through the tray would slow it down. A magnet under the cap would switch off the two stationary LED strips when the lamp closes.

<p align="center">
  <img width="32%" src="watch/prototype-G/stowed-G.png" alt="Collapsed spring and nested guides below the cap">
  <img width="32%" src="watch/prototype-G/guide-G.png" alt="Extended telescoping guide surrounded by the spring">
  <img width="32%" src="watch/prototype-G/lamp-G.png" alt="Extended assembly enclosed by the warm pleated shade">
</p>

**What has been tested**  
The [rigid fit study](Ori-G/study/fit.csv) found no interference at 56 sampled positions. These images are CAD renders. The spring could buckle or bind, and air leakage could change the opening speed. The [engineering notes](Ori-G/ENGINEERING.md) cover the remaining tests for retention, pinch protection, light output and heat.

## Start with a 17 g print

Print [guide 6](Ori-G/print/guide-6.stl) and [guide 7](Ori-G/print/guide-7.stl) upright in PETG. Check that the smaller sleeve slides under its own weight and stops at **34.33 mm** of travel. Follow the [unpowered test](Ori-G/FIRST-PRINT.md) before buying custom parts. Keep the spring and power disconnected for this check.

| Workshop task | Files |
| --- | --- |
| Inspect the assembly | [Closed STEP](Ori-G/closed.step) · [Raised STEP](Ori-G/raised.step) · [Exposed lift](Ori-G/raised-inside.step) |
| Print or machine parts | [STLs](Ori-G/print/) · [Individual STEP files](Ori-G/parts/) · [Tray DXF](Ori-G/quote/tray-through-mm.dxf) |
| Select and carve the cherry | [Wood notes](Ori-G/README.md#wood) · [Uncarved case](Ori-G/parts/case-before-carving.step) · [Transfer pattern](Ori-G/input/hand-transfer.dxf) · [Cut depths](Ori-G/input/carving.csv) |
| Price the prototype | [Shopping list](Ori-G/shopping.csv) · [Spring, shade and tray briefs](Ori-G/quote/) · [Buying order](Ori-G/README.md#spending-order) |

For the interactive shopping sheet, extract the [workshop kit](https://github.com/RomanSlack/retracting_lamp/releases/download/ori-g-80/Ori-G-80.zip) and open `watch/Ori-G-shopping.html` in a browser. Keep the image folder beside it. The sheet includes vendor links, a pack-price calculator and a message for the wood seller.

## Rebuild the CAD

From the repository root, use Python 3.12 and [uv](https://docs.astral.sh/uv/). These commands replace the generated G files in place.

```sh
uv venv --python 3.12 .venv
uv pip install cadquery==2.8.0 ezdxf==1.4.5
cd Ori-G
../.venv/bin/python lift.py
../.venv/bin/python check.py
```

[Geometry generator](Ori-G/lift.py) · [Fit and load checks](Ori-G/check.py) · [Airflow estimates](Ori-G/study/air.csv)

## Earlier designs

Revision G has fixed stops at 80%. [Revision F](README-F.md) used a scissor lift. Its [tabletop animation](watch/prototype-F/table-F.mp4), [exposed mechanism animation](watch/prototype-F/linkage-F.mp4) and [height viewer](watch/Ori-height-F.html) document that earlier design. Keep F rail exports and hardware separate from G.

The root `design/`, `cad/`, `quotes/` and `variants/` directories belong to F and earlier studies. Current build files live under [Ori-G](Ori-G/). [Browse the visual archive](watch/) or [download earlier packages](https://github.com/RomanSlack/retracting_lamp/releases/tag/archive-b-f).
