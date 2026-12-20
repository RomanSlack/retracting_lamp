# Ori 360

A lamp that folds into a hand-carved cherry box. Press the brass dot and a column of warm light rises from the lid.

![Ori 360 on a table, folding flush into its cherry case and rising again](watch/prototype-G/ori-rise.gif)

**Revision G · CAD prototype** &nbsp; / &nbsp; [Workshop kit](https://github.com/RomanSlack/retracting_lamp/releases/download/ori-g-80/Ori-G-80.zip) &nbsp; · &nbsp; [First print](https://github.com/RomanSlack/retracting_lamp/releases/download/ori-g-80/Ori-G-first-print.zip) &nbsp; · &nbsp; [Parts & prices](Ori-G/shopping.csv)

## From 24 arms to 8 sleeves

The first challenge was getting **236.8 mm of travel** out of a **64 mm wooden case**. The next was figuring out how many tiny joints someone would have to assemble by hand.

![Two synchronized CAD animations at the same scale. Revision F unfolds crossed metal arms while revision G extends nested sleeves inside one spring.](watch/prototype-G/ori-lifts.gif)

*The same cap, moving the same distance. Both CAD animations use illustrative timing.*

**D · 24 arms.** Two banks of six crossed pairs folded flat under the cap. In the [force study](archive/ENGINEERING.md), the spring could run out of lifting force just as the lamp tried to open.

**F · 20 arms.** Removing a stage and changing the drive geometry helped it start. The [parts list](archive/cad/BOM.csv) still called for 30 pivot screws, 26 short barrels and 26 washers. Each joint had to turn freely without letting the cap wobble.

**G · 8 sleeves.** The outer sleeve stays on the tray. As the cap rises, each inner sleeve picks up the next at its shoulder. One spring surrounds the stack. The idea is to slow the rise by metering air into the pleated shade through a small hole in the tray.

> **What still needs proving**<br>
> The rigid parts cleared [56 simulated positions](Ori-G/study/fit.csv). The long spring could buckle or rub, and leaks could let the cap rise too fast. The [bench plan](Ori-G/ENGINEERING.md) covers these risks before any powered or spring-loaded trial.

## The box stays the same

![Closed Ori lamp with a flush square cap, a brass center dot and a repeating carved pattern](watch/prototype-G/ori-g-closed.jpg)

The 360 × 124 mm footprint stayed fixed through the height studies. **80%** means 80% of the original 296 mm stroke. Including the feet, the lamp stands **66 mm closed** and **302.8 mm open**.

The plan is to cut the cap from the same piece of black cherry as the body so the grain runs in the same direction. The front pattern has [103 individual cuts](Ori-G/input/carving.csv), each with a marked tip and depth. [Wood selection](Ori-G/README.md#wood) · [Carving template](Ori-G/input/hand-transfer.dxf)

## Start with two sleeves

The first fit check takes about **17 g of PETG**. Print [guide 6](Ori-G/print/guide-6.stl) and [guide 7](Ori-G/print/guide-7.stl) upright. With the spring and power disconnected, check that the smaller sleeve drops under its own weight and stops at 34.33 mm of travel. [Full test procedure](Ori-G/FIRST-PRINT.md)

| Workshop | Revision G files |
| --- | --- |
| Inspect the lift | [Closed](Ori-G/closed.step) · [Raised](Ori-G/raised.step) · [Exposed](Ori-G/raised-inside.step) |
| Make the parts | [Printable STLs](Ori-G/print/) · [Machining STEP files](Ori-G/parts/) · [Uncarved case](Ori-G/parts/case-before-carving.step) |
| Plan purchases | [Shopping list](Ori-G/shopping.csv) · [Quote briefs](Ori-G/quote/) · [Buying order](Ori-G/README.md#spending-order) |

For the interactive shopping sheet, extract the [workshop kit](https://github.com/RomanSlack/retracting_lamp/releases/download/ori-g-80/Ori-G-80.zip) and open `watch/Ori-G-shopping.html` in a browser.

<details>
<summary><strong>Rebuild the CAD and animations</strong></summary>

From the repository root, use Python 3.12 and [uv](https://docs.astral.sh/uv/). These commands replace the generated G files in place.

```sh
uv venv --python 3.12 .venv
uv pip install cadquery==2.8.0 ezdxf==1.4.5
cd Ori-G
../.venv/bin/python lift.py
../.venv/bin/python check.py
```

[Geometry generator](Ori-G/lift.py) · [Fit checks](Ori-G/check.py) · [Airflow estimates](Ori-G/study/air.csv) · [Render the GIFs](tools/README.md)
</details>

<details>
<summary><strong>Explore the earlier designs</strong></summary>

The [design archive](archive/) traces the early height studies through the [five-stage scissor lift](archive/README-F.md). The [adjustable tabletop viewer](archive/watch/Ori-height-F.html) and [mechanism film](archive/watch/prototype-F/linkage-F.mp4) show F. Its rail files and hardware belong to that revision. G uses fixed stops at 80%.

[Earlier downloads](https://github.com/RomanSlack/retracting_lamp/releases/tag/archive-b-f) · [Full-resolution G render](watch/prototype-G/ori-g-table.jpg)
</details>
