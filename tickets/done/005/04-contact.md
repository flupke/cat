# 005.04 Resolve contact and self-contact

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [01](01-baseline.md)

Deliver a contact routine for deformable pairs, self-contact and rigid supports. Reuse the failure cases in [the motion studies](ticket.md#moving-blade-sliding-skin-and-self-contact). Agree on the correction interface with 03 before coupling.

1. Construct reproducible examples of a fan crossing a moving blade, two deformable surfaces meeting at an angle and a fold with a changing normal. Include complete containment, near misses and fast movement between clear endpoints.
2. Handle separating and sliding contact. Apply responses to both deformable bodies using their respective compliance. Keep rigid poses prescribed. Exclude only documented shared topology or attachment interfaces. Detect or subdivide unsafe motion between samples.
3. Measure intersections independently of the response routine. Track depth, pair counts, local volume errors and impulse or positional correction on each participant. Reverse input order and repeat with smaller steps.

## Acceptance

The disabled control must expose each seeded fault. Show a clean near miss, stable sliding and separation without adhesion, false contact on adjacent faces or unreported tunnelling. Quantify residuals and order sensitivity. Validate anatomical loading separately in 06.

## Failed check

Solver at `19653afa`. The first 48 Hz fold test failed at frame 9.5 (0.35417 s) during release. Refreshing contacts three times lost the active region as the closest feature changed. The BVH found 12 crossing pairs and depth reached 0.007687 BU. Refreshing the normals changed force by 3.19816 N. Repeat the fold at both rates and check the refreshed residual before using it on Pepper.

## Verification

Retaining candidate features through each step and recomputing closest points within minimization cleared the release failure. Reopened [Pepper.blend](../../../src/Pepper.blend) with automatic scripts off and repeated [152 samples](04-checked.csv) via `bpy.data.texts["Tissue / library.py"].as_module().load("check_contact").run()`. An independent finite difference check also confirmed the energy gradient and equal opposing net forces.

At 24 and 48 Hz the controls peaked at 30 blade crossings, 18 angled pair crossings and 20 fold crossings at test frames 6, 8 and 7. Corresponding estimated vertex depths reached 0.00629, 0.00691 and 0.01463 BU. With a 0.002 BU margin, 0.012 BU search and 1,500 N/m penalty, the pair moved up to 0.005394 and 0.004435 BU under opposing 0.03066 N reactions. Contacts released. No enabled crossings, penetration, containment, degenerate faces, anchor drift or unsafe swept intervals. Worst local volume error reached 4.848% at fold frame 7 and whole error 0.09331%. Peak refresh error was 0.00003645 N. Body reversal changed positions by at most 0.00000745 BU and halving the step by 0.0006211 BU at fold frame 9. Reopened solve time was 4.91 s.

The 0.001880 BU thin resting shell and 0.0022 BU near miss stayed free. `contact.audit` rejects a contained shell. The fast pass had clear endpoints and 69 crossing pairs midway. `contact.swept` flagged three feature sets. It bounds linear vertex paths. Use actual rig subframes for curved motion and only exclude shared topology and documented end footprints. A force residual alone cannot rule out missed contact.
