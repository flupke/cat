# 005.16 Connect the neck, chest and flank

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [12](12-stride.md)

Deliver the axial skeleton and tissues from neck base to the pelvic boundary, including the trunk side of all limb interfaces. Preserve the existing head and tail controls.

1. Fit rigid spine segments and trunk attachments around the accepted rib cage. Coordinate boundary IDs with 13 and 14. Reuse 08’s local chest attachments, assigning each crossing muscle to a single owner.
2. Connect broad sheets, fascia, fat and sliding skin across the sternum, back and flank. Define shared contact surfaces and transition weights at neck and tail base. Leave limb geometry to the regional owners.
3. Test chest sway, spine flexion and asymmetric reach. Compare the tracked chest and flank patches, face motion and tail trajectory with 01. Provide a boundary map and collision exclusions for 17.

## Acceptance

Show a continuous envelope with no duplicate attachment, loss of chest fullness, seam ridge or driven head and tail drift. Report boundary displacement and strain through the test poses. Identify any interface requiring combined testing in 17.

## Failed check

Evidence at `7aecb2ea`. The first blended sternum crossed one medial triangle pair at frame 15 near (-0.16, -0.71, 1.06) BU. At 8, 11 and 27 the posterior extension from 13 crossed external oblique in the strip from Y 0.37 to 0.47 BU. Recheck with the narrower sternum treatment, a gradual transfer of that strip to axial and hind tissue and the updated 13 material.

The posterior taper cleared the early 13 and 16 overlap, and the revised sternum passed 15. Including the femora from 14 exposed 48 triangle hits with the right external oblique at frame 27. Evidence to refit the posterior origin, check right axilla at 21 and test every rigid limb support.

## Failed check

Evidence at `7aecb2ea`. Joining the first hind surface exposed two crossings near vertex 39770 at 37.25. A taper cleared them but compressed triangle 10883,10890,10889 to a minor stretch of 0.342 at 52.75. Correct the overlap mechanics and repeat the boundary checks with 15.

## Verification

The [trunk study](005-16-trunk-1080p.mp4) shows the four cervical and three lumbar links, paired longissimus and external oblique sheets, fat section, sternum and off-walk tests. The rib cage is shared with 02 and pelvis with 14. The existing shoulder groups retain the chest attachments. Each new sheet excludes only its own rib and pelvic footprint from contact. See [boundary weights](16-boundary.csv) and [reopened constraints](16-rig.txt). Maximum inspection mesh error was 0.00000184 BU at 79.25 with Travel.

The 192 nodes and 336 elements support 7,519 skin points. [886 keys](16-keys.csv) and [880 intervals](16-intervals.csv) include Stroll at 96 Hz, chest sway, flexion, both reaches and the deep crouch. No crossings. Worst local volume error 1.721% at 39 and whole 0.03494% near 40.875, tendon extension 0.399%, active fibre ratio 1.4865, interpolated attachment drift 0.00008861 BU in crouch 14 and fat drift 0.00656% at 20.875. Maximum force residual 9.87 × 10⁻⁶ N. Free stretch 0.838 to 1.149, transferred 0.4497 to 2.138, peak slip 0.00538 BU. [Removing envelope loads](16-loads.csv) changes the deep tissue and carrier. [Ten reopened steps](16-reopen.txt) reproduced the solutions to within 0.0000001 BU.

[Forelimbs and trunk](16-combined.csv) cleared 385 poses and 384 midpoints. The sternum turn peaked at 13.65 degrees at 53. Minimum minor stretch 0.37047 at 48 is on fixed geometry. [Changed faces](16-adjacent.csv) span 0.3977 to 2.276. [Frozen patches](16-patches.csv) at 37 measure 0.13519 and 0.31016 BU² on chest and flank against 0.12705 and 0.25027 originally. Face and tail have zero drift. The [neutral check](16-neutral.csv) and [contours](16-contours.png) show a 2.21% narrower combined shoulder. At 48 the forward arm reduces the rib section by 4.39% from simulated neutral at Y −0.52. [Section traces](16-sections.csv) show less than 0.13% loss from the axial solve alone at that plane.

The hip transition now tapers the incoming field and relaxes the shared sheet. See the [flank comparison](16-hip.png), [walk](16-hip-Stroll.csv) and [13 crouch poses](16-hip-crouch.csv). On the revised hind leg, 129 poses and 128 interpolated checks cleared the original failures. Posterior minimum minor stretch 0.51356 at 47, minimum area ratio 0.57296 at 52.75 and maximum major stretch 2.1062 at 31. Recheck the entire joined surface, shared fat volume and neck folds through the full range in 17.

The [hip boundary map](16-hip-map.csv) identifies 2,124 freely relaxing IDs. Two shallow cervical folds in the right crouch view originate in the 13 surface. Recheck them on the joined skin.

## Failed check

Evidence at `babb6997`. Reopened after the combined test. On triangle 41239,36410,41198 the dot product of normals between 15.75 and 16 is above 0.999 before the shared transition and −0.23226 after it. Minor stretch reaches 0.332 at the midpoint. Correct the ventral transition and rerun the joined intervals.

## Verification

Reopened after the combined midpoint check. The earlier film and tables above document the first transition. The final [revised trunk study](005-16-trunk-refit-1080p.mp4) uses the broader medial transition behind the arm. It affects 459 [weights](16-revised-map.csv) and keeps the [posterior treatment](16-revised-hip.csv). In the forelimb and trunk test, [before](16-turn-before.csv) and [after](16-turn-after.csv) show the same triangle on three previous shoulder histories. At 15.875 its minor stretch improved from 0.332 to 0.640 and the turn across a quarter frame fell from 103.43 to 2.59 degrees.

The [forelimb and trunk scan](16-revised-fore.csv) clears all 770 samples of crossings. The still unsupported hip edge reaches 0.292 there. With the hindquarters present the [full join](16-revised-all.csv) spans 0.41946 to 2.20389. The smallest area ratio is 0.42228 at 48. A continuous signed bound stays above 0.42226. The [reopened test](16-confirm.txt) repeats the axial loads. On the [shared columns](16-revised-columns.csv), peak interpolated fat volume drift 0.01022% at 4.125, minimum Jacobian 1.76 × 10⁻⁷ at 20.75, no crossing. Use embedded `trunk.py` at 148d5e75 for the full-body build. The [updated sections](16-revised-sections.csv) show 0.13519 and 0.31020 BU² at 37.
