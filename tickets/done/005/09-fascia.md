# 005.09 Couple fascia and fat to muscle

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [06](06-pressure.md)

Deliver a continuous connective sheet and deformable fat layer for the chest and arm. Start with the accepted pair. The supervisor repeats the comparison over all groups in 12.

1. Define fascia rest tension, sliding attachments and where the envelope bridges adjacent muscles. Fit a varying thickness of fat behind the foreleg and over the chest. Share the outer surface convention with 10.
2. Couple the envelope back to the muscles. At fixed pose and activation compare the bare pair, fascia alone and fascia with fat. Measure the effect on both the muscle bulge and the free surface.
3. Track a cross-section through the fold as it closes and releases. Measure minimum thickness, volume displacement, local compression and contact depth at the fold and its margins.

## Acceptance

Show that the envelope restrains a bulge, soft tissue moves into adjacent space and a gap is bridged without erasing blade travel. Reject negative thickness, trapped overlap or a surface that follows passively with no effect on the underlying tissue. Publish the surface IDs and test results for 12.

## Verification

The [cutaway](005-09-fascia-1080p.mp4) follows the material interfaces and fold section. A [comparison at 40](005-09-fascia-1080p.mp4#t=11.04) holds both pose and drive fixed. Fascia displaced lateral vertex 41 inward by 0.003259 BU, adding fat increased it to 0.004193 BU, and halving grid spacing changed it to 0.004207 BU. [Increasing lateral drive](09-fixed.csv) from 0.03 to 0.48 moved the outer layer by up to 0.02555 BU and the fold by 0.02113 BU. Repetition gave identical positions.

The embedded `fascia.Support(B)` builds a sliding membrane in a rib-local lateral chart. This reduced pressure model uses 0.065 N/m pretension and a 0.04 BU grid, not a closed three-dimensional solid. The chart provides reaction forces, with contact evaluated against the current muscle samples. The `extension` module integrates a smooth velocity field between rest and the internal surfaces. Pressure displaces the overlying tissue, with clearance constraints spreading corrections across neighbours. The reconstructed material surfaces follow the raw neutral skin IDs, including the inside of the arm. For support P use `state=P.wrap.coupled(X,T,drive)`, then `q=P.evaluate(state['positions'],T,full=True,sol=state)`. Feed q's rest points, faces, IDs and outer positions to 10. Use `reconstruct.Columns(P).solve` on the outer surface with the solved positions and exchange field for the actual inner fascia and thickness. The pressure grid is internal to the solver.

[91 tests](09-tests.csv) took 260.33 s total and peaked at 1,036,228 KiB per process. Maximum force residual was 0.00000983 N at 46.75. Worst element volume change was 5.466% in the high-drive test at 40 and maximum whole drift was 0.04854% at 58. Zero anchor error or penetration. The membrane bridged up to 0.07994 BU above its support at 48.5. The blade travelled 0.4422 BU along rib Y versus 0.21994 BU on the upper surface.

[257 samples](09-intervals.csv) at eighth frames including the actual 84 solved keys showed no inversions, crossings or trapped overlaps. Thickness reached 0.003901 BU at 29.5 and 0.01364 BU in the fold at 37. The fold held 4.14 to 4.54 ml as the margin exchanged tissue. Total reconstructed volume was 101.30 ml with peak drift of 0.01353% at 46.875. Reopened and reproduced seven load solves including peak flexion. All 84 material and sliding skin samples cleared the two heads and rigid supports. Check additional thin sheets in [09b](09b-sheets.md).

## Verification

Repeated with the accepted 06 refit. The [updated section](005-09-refit-1080p.mp4) and [stationary controls](09-refit-loads.csv) at 40 show 0.003055 BU inward displacement at lateral vertex 41 with fascia, 0.004050 BU with fat and 0.004064 BU at half grid spacing. Strong lateral activation moved the outer layer by 0.03380 BU and the fold by 0.02800 BU. Repetition was exact. The membrane bridged 0.07996 BU at 48.5. Travel along rib Y measured 0.44221 BU at the blade and 0.21904 BU on the surface.

The [91 load tests](09-refit.csv) took 92.15 solver seconds and peaked at 1,039,632 KiB per process. Maximum residual was 0.000009041 N at 49.5. Maximum local error was 4.743% under high lateral drive at 40, whole error 0.04817% at 58. No overlap, penetration or attachment drift. [257 samples](09-refit-intervals.csv) show 101.30 ml total volume with at most 0.01356% drift at 41.25. The thinnest region measured 0.003899 BU at 29.5 and the fold retained 0.01325 BU at 37. [Reopened verification](09-reopen.csv) reproduced seven loads exactly and all 84 support surfaces with zero crossings. The flank sample on this partial support retained only 72.56% at 38. Recheck on the assembled shoulder with the explicit transfer boundary before accepting 12.
