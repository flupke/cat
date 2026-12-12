# 005.09b Stabilize loading of the thin sheets

[Board](ticket.md#dispatch-board) · Split from [09](09-fascia.md)

The pair passed 09, but applying the same load iteration to the first eight-muscle prototype drove the thin latissimus through the long head at 34 and into the ribs at 37 and 40. The residual at 34 was 0.01527 N. The 08 fit is being revised separately.

Use the 08 prototype as a test fixture. Keep the existing pressure law. Carry the prior pose and elapsed time consistently into the loaded solve. Exercise the full path, especially the failed poses, and check strength of coupling, convergence, volume, collisions, between-key motion and settling. Supply a callable for the combined retest on the accepted 08 revision in 12. Do not bind the render skin here.

## Failed check

Solver at `a8f86c01`. Cycle 1 closed with 0.01214 BU of latissimus drift. Advancing through a second pass left 0.0000129 N residual at 30, above 0.00001 N. Repeat continuation with consistent prior states and check the force residual on the loaded branch.

## Failed check

Solver at `7b96c4bc`. With 08 prototype dee2d7eb, the 26 entry ramp and twelve settling steps cleared through 27.5. At 27.75 the retried pressure step still exceeded the force limit at 0.00055243 N. No overlap or depth. Restart at 27.5 and check the force iteration and contact feature selection.

## Failed check

Solver at `7b96c4bc`. After the single-step contact cache cleared the 27.75 error, the deltoid at 56.75 differed by 0.00835665 BU from the preceding cycle. Adjacent keys agreed. Recheck the affected contact, half steps and energy before selecting settled playback.

The 56.75 contact switch transferred 0.020451 BU to the support and 0.018214 BU to the sliding sheet. Recheck deltoid damping under the envelope.

## Failed check

Solver at `6651707f`. With added deltoid damping the repeat difference at 56.75 fell to 0.00000221 BU. A stricter per-corner test of the reconstructed fat found a negative local determinant at frame 38 on the face 38993,39006,38991 even though the entire prism stayed positive. Correct the thickness bound and repeat discrete and interpolated checks.

## Verification

Use `coupling.initialize` at 26 (eight approach steps and twelve holds), then `advance` at 96 Hz with previous accepted positions. Each nonlinear iteration references that same prior state. Keep contact candidates within a step and add 2 × 10⁶ N s/m⁴ co-moving sliding resistance to the loaded deltoids. The [516 advances](09b-path.csv) over four cycles stayed below 10⁻⁵ N, worst at 53.5. [Reopened repeats](09b-m2.csv) reproduced 33 steps exactly. [1,036 samples](09b-audit.csv) had zero depth, intersections and sweep alerts. Peak local error 4.7003% at 40.875, whole 0.09284% at 28.125, anchor 0.00044827 BU at 46.875. [Last wrap](09b-wrap.csv) differed by 0.000455 BU.

[Unloading](09b-controls.csv) moved the receiver by up to 0.006121 BU at 37. [35 half-step tests](09b-release.csv) differed at endpoints by up to 0.001211 BU at 28.25. [Alternative seeds](09b-branches.csv) still admit local minima around 55. The forward and tighter 56.75 solves agree within 0.000001 BU.

Bound all three corner Jacobians through column depth and distribute spare volume. [Two settled cycles](09b-column-intervals.csv) and [wraps](09b-column-wrap.csv) retained positive local volume, minimum 1.27 × 10⁻⁷ at 48.5, interpolated drift below 0.0134%. Thickness changes rapidly inside the fold at 39.75 to 40. [Reopened final cycle](09b-M3-check.csv) reproduced 129 inner and outer surfaces within 10⁻⁸ BU and [earlier pair](09b-pair-reopen.csv) kept the same exterior. See [09](09-fascia.md) for the layer study.

Supplemental [column bounds](09b-column-corners.csv), [depth caps](09b-column-cap.csv), [release](09b-column-release.csv), [surface](09b-outer.csv), [unloaded](09b-unloaded.csv) and [prior fixture](09b-prior.csv) checks include 70 solved half steps and all eight depth corners per face. Minimum normalized projected area 0.2 within 10⁻¹⁰.

The [initial ramp](09b-setup.csv), [settling by muscle](09b-settling.csv) and [frame repeats](09b-repeat.csv) distinguish residual differences from motion within the cycle.
