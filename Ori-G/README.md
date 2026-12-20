# Ori 360 G • simplified 80% prototype

Open [the shopping sheet](../watch/Ori-G-shopping.html) after extracting the full archive. Keep its three image files beside it in watch/prototype-G. [Start with the two-sleeve check](FIRST-PRINT.md). G is a separate candidate. Keep revision F for comparison and keep the parts separate.

The case remains 360 × 124 × 64 mm. With the feet it is 66 mm above the table when closed. The 110 mm cap rises 236.8 mm, ending 300.8 mm from the wooden bottom and 302.8 mm from the table. G has fixed stops at this height. The earlier slider and rail exports apply to F.

## What changed

Eight rounded rectangular sleeves replace 20 scissor links, 26 short pivot barrels, 30 standard pivot screws, 26 washers and ten sleeve sizes. The through shafts, machined cranks and damper disappear too. The round wire spring is intended to raise the cap. A low-leakage shade and adjustable effective air inlet would slow it. Two stationary light strips stay on the tray. A normally closed magnetic switch would open the lighting circuit when the cap approaches. The central push latch retains the click. The cap is resawn from matching cherry.

There are eleven distinct STL files. Print each once except spring-seat, used twice. The 28 solids in each endpoint include space reservations. Small fasteners, adhesives, terminal leads, flexible latch fingers and protection devices are omitted. Solid counts across revisions use different detail levels. The 21 shopping rows include alternatives, packs and quote requests. See [shopping.csv](shopping.csv). No order, quote or supplier approval exists.

## Spending order

1. Trial two sleeves with scrap PETG. At $12.34/kg, 16.6 g costs about $0.21 before waste or print service. The whole guide set alone uses about 106 g. A $12.34 spool plus the two catalog latch pieces at $2.90 is $15.24 before delivery and tax. Reuse filament where possible.
2. Ask for feasibility using the three briefs in quote/. Price the spring and sealed shade before machining. If either is unsuitable, hold G at the hand-operated stage. The available price evidence cannot establish total savings against the unquoted F design.
3. All priced main rows together are $174.84 at full pack cost, excluding quotes, consumables, thermal protection, machining, shipping, tax, labor and alternate products. A reused adapter, scrap brass and existing screws or finish reduce this. Amazon prices came from product pages on December 20, 2026 in a separate signed-out session. Confirm the variant and actual delivery address. Prime shown means the listing displayed a free Prime offer.
4. Trial a blank cap and temporary body before cutting the final cherry. The guide, preload and shade must be tested together to establish centering and descent effort.

## Wood

Green Valley's eBay item 256412589190 explicitly lists black cherry and kiln drying. Its dimensions are approximate. The seller may ship a different piece from the photo and lists no returns. Seek straight quartered heartwood with grain along the long direction, radial movement across the width. Ask for 420 × 145 × 70 mm clear after flattening plus a 125 × 125 × 10 cap slice from the remaining length. Allow for kerf. Check both faces, end grain, twist, moisture and cracks before machining. [Listing](https://www.ebay.com/itm/256412589190)

Use parts/case-before-carving.step for G, never the inherited inputs. Cut shallow chips from input/hand-transfer.dxf using input/carving.csv. Maximum target depth 1.266 mm. Stop by 1.4 mm. Align the cap grain with the case, condition together and seal both sides. At equal radial response and 6% moisture the model leaves 0.695 mm on the tight side including 0.5 mm offset. Check for cupping and seasonal misalignment. If the 6 mm cap warps, return to a balanced veneer sandwich. Color test [US Osmo 3031](https://osmocolorusa.com/product/polyx-oil-high-solid/) on waste. It is a matte alternative to 3062. Follow the finish label including oily waste precautions.

## Prototype files and limitations

See [the lift and test notes](ENGINEERING.md) before using the STEP files. Run lift.py and check.py from this directory with Python 3.12, CadQuery 2.8.0 and ezdxf 1.4.5. They regenerate the geometry and logs in place. Print the two test files before any other part. The shelf, mast and spring seats need load-tested attachment and secondary retention. The model is unqualified for loaded or unattended operation.
