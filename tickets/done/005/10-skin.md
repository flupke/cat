# 005.10 Solve sliding skin and folds

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [06](06-pressure.md)

Deliver a material skin patch with tangential freedom, stable tracking and self-contact. Use [the previous sliding and fold results](ticket.md#blender-proof-of-concept) as comparisons.

1. Define rest shape, stretch, shear, bending, slack and regional tethering over a moving support. Share the interface with 09. Use the same perimeter and support motion for the tethered control and sliding variant.
2. Track the same patch relative to both blade and muscle. Preserve point identity through a closing fold and separate it cleanly on reach. Exercise contact between distant regions of the same sheet.
3. Measure triangle area, both principal stretches and boundary distortion across the same samples. Inspect intermediate frames for foldovers, crossing, hovering and abrupt changes of nearest support.

## Acceptance

Show sliding under a moving bulge and repeatable folding without a reversed or intersecting sheet. Compare the worst compression and border strain with the tethered control. Supply stable surface coordinates to 11. Reserve claims about Pepper’s actual axilla for 12.

## Verification

[Tethered versus sliding](005-10-skin-1080p.mp4) uses the same 4,696 raw material IDs, 9,075 faces, fixed perimeter and support motion from the 06 pair. The [84 keys](10-skin.csv) are at 48 Hz or finer. This isolates skin behaviour before binding the character. The earlier Tissue PoC used an open patch on the old posed skin and measured a different area statistic.

In Blender, load `skin` from the Tissue library. Use `skin.pepper(rest,faces,ids)` and `sheet.solve(outer, previous=state, dt=seconds)`. Positions retain the raw point order. The returned triangle ID, barycentric coordinates and normal displacement track each material point. The membrane has shear, area and bending resistance. The shoulder allows up to 4.5% slack. Tethers tighten near the wrist. Each sample starts from its own support and uses 64 relaxation iterations. Prior positions provide velocity and the side of contact.

Worst triangle area retention improved from 44.17% to 60.97% at 38. Minimum principal stretch rose from 0.350 to 0.437. Maximum stretch fell from 2.499 at 38.5 to 1.922 at 48. Worst perimeter area RMS fell from 20.90% to 17.99%. Mean overall RMS fell from 19.03% to 13.11%. The patch centroid moved up to 0.340 BU relative to the blade attachment and 0.130 BU relative to the long belly. Maximum tracked patch slip reached 0.03701 BU at 37.75. No perimeter slip, hovering, reversals or self-crossings at solved samples or 83 sliding midpoints. Deep clearance passed at solved keys.

The [separate fold test](10-fold.csv) uses [this geometry](10-fold.py). At 24, 220 contact constraints increased the gap from 0.000616 to 0.002893 BU with 0.001196 BU maximum depression. The lowest protected gap was 0.002782 BU at 22 and 26. The fold reopened exactly, without crossings or reversed triangles. These are discrete checks.

Reopened with automatic scripts off. Repeated poses 27, 37, 48 and 59 matched exactly. The 84 skin solves took 11.08 s and peak process RSS was 1,172,236 KiB. A separate joint test over the pair with 09's reconstructed fascia and fat also cleared every solved sample. Reserve the full shoulder decision for 12.

## Failed check

Surface at `a8f86c01`. With the eight-muscle prototype at 39, four signed-normal checks failed. Triangle 38060, 38074, 38058 retained 78.17% area, with signed ratio -0.0733 against the original support face. Its material points had moved around the bend. Comparing with the current carrier normals gives a positive dot product of 0.9842. No BVH crossing was found. Recheck orientation at the current material coordinates and repeat the original fold and movement tests.

## Verification

Reopened the corrected diagnostic and repeated the original skin and fold tests. All output positions matched byte for byte. The solver now compares each material triangle's orientation with the mean normal of the three support faces currently carrying its vertices. On the [eight-muscle test fixture](10-carrier.csv), all 129 keys and 128 interpolants have a positive normal dot product, with minimum 0.50066 at frame 48. Independent BVH self-crossing checks returned zero. These results validate the orientation test on the first fixture. Recheck with the revised muscle material before release.

## Verification

Reopened the unchanged skin solver with the new support and reviewed the [sliding and self-contact comparison](005-10-refit-1080p.mp4). Across [84 poses](10-refit.csv) sliding improved minimum triangle area retention from 44.48% to 60.81% and minimum principal stretch from 0.350 to 0.436, both at 38. Peak stretch dropped from 2.547 at 38.5 to 1.922 at 48. Worst perimeter RMS area error fell from 0.209 to 0.180. The [tracked surface](10-refit-carrier.csv) moved 0.3413 BU relative to the blade at 40 and 0.1242 BU relative to muscle at 44. Maximum material coordinate step was 0.01087 BU at 42.5. Neutral repeated to machine precision. The reopened run took 11.54 s and peaked at 1,104,604 KiB.

All [isolated midpoints](10-refit-midpoints.csv) and [coupled midpoints](10-coupled-midpoints.csv) cleared the pair and bones. Peak normal separation was below 0.000422 BU on the isolated interpolant and 0.000560 BU with fascia and fat. [Coupled skin](10-coupled.csv) retained at least 59.62% area at 49. The [separate fold test](10-refit-fold.csv) closed and released with no crossings. This validates the sliding method on the pair. Recheck all layers and the transition to unsolved skin on the actual character.
