# 005.05 Fit two contacting shoulder muscles

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [02](02-bones.md)

Deliver rest volumes and tendon footprints for a triceps long head and one contacting neighbour. Trace [the shoulder and elbow plates](ticket.md#fit-the-anatomy) on the accepted rigid geometry.

1. Choose a neighbour that genuinely contacts the long head on Pepper’s path. Identify the overlap region in the plates and show both muscles in cross-section. Fit distinct asymmetric shapes, fibre paths and broad or narrow attachment regions as appropriate.
2. Attach the long head from blade to olecranon. Define tendon routing around the elbow and sample it in the two isolated joint tests from 02. Use the footprint on each bone to drive that end.
3. Supply clean rest elements, boundary faces and passive and active test curves for 06. Keep both new volumes out of the final skin path during this test.

## Acceptance

Demonstrate correct endpoints through flexion, positive rest volumes, no initial penetration and a pose that brings the surfaces into contact under load. Show how the new attachment differs from the original Shoulder to Arm path. If the proposed pair never meets, return the contact evidence and select a better anatomical neighbour.

## Failed check

Anatomy at `fb6cac11`. In draft 1a014e69 the long head jumped about 0.028 BU relative to the ulna from 39 to 40 and switched back at 44. Forward continuation at 41 reached 0.01766 J and 11.58% tendon extension. Reverse continuation reached 0.01434 J and 4.015%. Neither result crossed the bone. Compare the distal path across both directions before accepting a revised fit.

## Verification

Corrected the two distal sections and aligned fibres with the centreline at the long head insertion. The [cutaway](005-05-pair-1080p.mp4) shows the broad long head running from [the blade](scapula-inner-78.jpg) to [the ulna](ulna-86.jpg). The lateral head begins on the humerus and presses across the outer long head. The [section at 41](05-pair-41.png) cuts 0.39 BU down the humerus. The Arm comparison keeps the same rest point on the humerus. It misses the insertion by 0.11018 BU at 41.

The embedded `pair` module supplies `bodies(refine)`, `targets`, `exclude`, `rigid`, `initial` and `activation`. Each rest volume has 99 vertices, 240 positive tetrahedra and 176 boundary triangles. Rest volumes are 10.91677 and 2.85659 cm³. Only end caps are attached, with 0.00161 to 0.00523 BU between the refined attachment points and bone surfaces. Minimum neutral skin cover was 0.02056 and 0.00552 BU. Neither volume drives the skin yet.

[105 fits](05-pair.csv) cover neutral, isolated blade, isolated elbow and combined motion at every integer 27 through 59, plus five passive controls. The inferred [walking drive](https://doi.org/10.1113/JP287448) peaks three frames after left touchdown at 0.48 and 0.58. It is independent of length. Pair contact spans 35 through 45, peaking at 0.09531 N at 40. Disabling contact there yielded 38 crossing pairs. Enabled fits had no crossings, anchor drift, penetration or inversions. Local volume ratios spanned 0.95631 in the passive control at 41 to 1.04623 during Stroll at 41. Peak whole drift was 0.07176% during isolated flexion at 41. Tendon extension peaked at 5.601% in the isolated elbow at 37. Repeated the fits with the revised lateral tendon material from 05b. Rest geometry and attachment points are unchanged. See [the refinement check](05b-tendon.md).
