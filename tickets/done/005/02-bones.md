# 005.02 Fit the left shoulder skeleton

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Start from the untouched character

Deliver rigid collision surfaces and attachment landmarks for the rib cage, left blade, humerus, radius and ulna. Use [the shoulder plates](ticket.md#fit-the-anatomy) and [003’s timing](../../done/003/ticket.md#verification).

1. Fit closed solids to Pepper’s proportions. Provide stable IDs, joint axes, joint surface pairs, attachment footprints and the available space for the muscular sling. Identify the olecranon explicitly.
2. Sample existing controls without changing the Stroll curves. Strip inherited scale and shear from rigid motion. Report any difference between the rigid joint path and the visible rig before proposing a correction.
3. Move the blade with the elbow locked, then flex the elbow with the blade and upper arm fixed. Measure clearance and joint separation during each test and from 27 through 59.

## Acceptance

Show the solids over the rig at the extrema. Report worst changes in rigid distances, joint alignment and clearance in scene units. Reject unexplained overlaps, disconnections, lost sling space or changed paw paths. Supply bone transforms and landmark IDs that 05 can consume.

## Verification

Reopened [Pepper.blend](../../../src/Pepper.blend) with automatic scripts off. Reveal `Tissue | 02 Shoulder bones` in the Outliner. The [rig overlay](005-02-bones-1080p.mp4) compares [flexion](02-bones-41.png) and [extension](02-bones-58.png). The armature, Stroll keys and paw paths are unchanged.

The old Forearm.L pivot leaves the original skin by about 0.125 BU at 40. A 0.640 BU humerus and 0.670 BU forearm fit the neutral contour with 0.01353 BU minimum cover. They follow the original shoulder centre, wrist and elbow bend plane. The new elbow is 0.07931 to 0.11040 BU from the original pivot, farthest at 58. Edited shoulder to wrist spans must stay strictly between 0.030 and 1.310 BU. Stroll peaks at 1.30326. During swing the old skin still excludes the ulna by up to 0.14172 BU at 42. Check enclosure with the solved surface in 12.

The [clearance table](02-rigidity.csv) covers neutral plus 129 quarter-frame poses per trial from 27 through 59, with blade alone, elbow alone and both. No pair or self crossings. Peak edge drift was 5.69 × 10⁻¹⁶ BU, shoulder centre error 4.32 × 10⁻⁷ at 37.25 and elbow error below 10⁻¹⁵. Sampled vertex-to-surface joint gaps were 0.00329 to 0.00633 BU. Minimum sling clearance was 0.06627 at 33. Native display and numerical supports differed by at most 9.03 × 10⁻⁷ BU at 91 across those 129 combined poses and 97 Travel-on frames.

The left blade peaks relative to the ribs at 58.75 and sinks at 42. The socket moves caudally through support and forward in swing, consistent with the [X-ray study](https://pubmed.ncbi.nlm.nih.gov/8714697/) and [003 timing](../../done/003/ticket.md#verification). Use `bpy.data.texts["Tissue / library.py"].as_module().load("bones")`. Its `geometry()`, `transforms(rig)` and `footprints()` share the five support IDs. Apply each rigid transform to its rest points, including `triceps.long.origin` on blade.L and `olecranon` on ulna.L. Travel is separate.
