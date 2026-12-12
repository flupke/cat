# 005.08 Complete the left shoulder muscles

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [06](06-pressure.md)

Deliver the remaining left shoulder and upper arm volumes, retaining the validated pair. Own the local chest attachments and define the boundary with the future trunk in 16.

1. Use [the anatomical plates](ticket.md#fit-the-anatomy) to map serratus, infraspinatus, deltoids, triceps heads, teres major, pectorals and latissimus. Document any grouping, attachment and layer order. Preserve broad sheets and the gap for axillary fat.
2. Fit each group to the rigid and soft neighbours in rest pose. Supply fibre directions and independent activation curves. Mark inferred parameters. Distinguish support under load from shortening.
3. Add groups incrementally to the pair test. Check isolated blade glide, elbow flexion and the combined stride. Give 09 and 10 the actual moving outer surface and group IDs.

## Acceptance

Show labelled sections through the shoulder and axilla at 27, 34, 37 and 43. Report the first contact and worst local error per group. Stay within the bounds set in 06 and preserve its reciprocal pressure result. Reject unsupported hollows, displaced insertions or intersecting layers.

## Failed check

Anatomy at `f06b8736`. The first direct fit crossed the ribs at 27 with 18 latissimus pairs. At 34 the latissimus and pectoral had 38 and 4 crossing pairs respectively, and the pectoral tendon elongated 12.15%. Reproduce with the frame 34 transforms, the full group activation and a cold start. Recheck attachment and routing against ribs through the entire motion.

## Motion recheck

Anatomy at `f06b8736`. At 37.875, interpolated normals incorrectly dropped an edge contact between the long head and latissimus. Supplementary edge tests cleared the stride, but at 48 serratus element 58 lost 11.32% of its volume. At 39.125 pectoral interpolation reached 28% error. Adding 09 pressure in this trial also caused long head and latissimus overlap at 34 and latissimus and rib overlap at 37 and 40. Hold this fit and recheck load transfer after correcting the anatomy.

## Failed check

Anatomy at `f06b8736`. Adding the quarter step at 26.25 to the repeated test led to 12 infraspinatus and deltoid crossing pairs at frame 35 on the third pass. Check the collision predictor across changes in initial conditions before accepting playback.

## Failed check

Anatomy at `f06b8736`. The full stride passed after adding substep retries. Isolated elbow interpolation at 45.375 still changed local volume by 7.214%. Solving at 192 Hz exposed long tendon stretch of 6.0442% at 36.875. Hold the pair geometry and provisional limits fixed while checking the new sheets.

## Failed check

Anatomy at `6bc7ce85`. With the revised tendon, the 192 Hz trial advanced through 28.75 then failed at 28.875. The long head and latissimus had 26 crossing pairs, 0.00843 BU depth and a 0.16949 N residual. Supply actual intermediate transforms and verify contact retries at this resolution before acceptance.

## Verification

Reviewed the [moving sections](005-08-shoulder-1080p.mp4) at [27](08-shoulder-27.png), [34](08-shoulder-34.png), [37](08-shoulder-37.png) and [43](08-shoulder-43.png). In plate order, serratus spans the ribs and medial scapula. Infraspinatus and the grouped spinodeltoid and acromiodeltoid cover the outer blade and insert on the humerus. Teres major wraps the inner blade. Grouped pectorals attach the sternum to the medial humerus. The local latissimus attaches at chest Y 0.081 BU, the boundary for 16. The insertion leaves space for fat behind the arm.

[First contacts and volume extrema](08-groups.csv) and [group motion](08-motion.csv) use separate inferred activations. At 40 deltoid drive 0.50 coincided with mean fibre ratio 0.920. Infraspinatus at 52 supported load at 0.55 with ratio 1.002. Serratus and pectoral stretches reached 1.488 and 1.637 at 48. Treat the sheet properties as estimates. Isolated blade and elbow peaks were 3.087% and 4.568% local volume change. [Stationary controls](08-fixed.csv) moved the receivers by 0.001517 and 0.004399 BU, disabled below 0.0000003 BU. [Independent ramped tests](08-fixed-verify.csv) remained reciprocal after subdivision, with 6.229% worst local error.

Reopened and reproduced three cycles in 139.54 solver seconds. [257 samples](08-verified.csv) include midpoints between 96 Hz keys. Peak lateral loss was 4.753% at 40.875, whole drift 0.0556% at 34.125, tendon extension 2.538% at 42, anchor drift 0.000449 BU at 46.875 and endpoint difference 0.000425 BU. No crossings or sweep flags. The [192 Hz repeat](08-fine.csv) and [sixteenth-frame checks](08-hot.csv) use real rig midpoints. Failed predictions retry two half steps, then solve again over the original step. Supplying the 28.8125 and 29.0625 poses cleared the early failures. The optional contact list for 09b lasts one physical step. Eleven reopened ordinary solves, including 27.75 and 40, reproduced the same coordinates after that change.

The [rate comparison](08-rate.csv) on cycle three found mean displacement 0.0000684 BU and peak 0.00432 BU on pectorals at 48.125. Direct common keys differed by up to 0.00297 BU at 53. Endpoint mismatch stayed at 0.000425 BU. Dividing by the shorter sample interval raised the apparent velocity discrepancy from 0.04079 to 0.08157 BU/s. Check the actual periodic surface separately. At 192 Hz peak local and whole errors were 4.735% and 0.05112%.
