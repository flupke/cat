# 005.17 Integrate the full character

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [13](13-forelegs.md), [15](15-hindlegs.md), [16](16-trunk.md)

Integrate the accepted regions in the live character using one consistent control and playback path. Preserve the last accepted shoulder revision for comparison.

1. Join the trunk, forelimbs and hindquarters by their boundary IDs. Resolve duplicate supports, contact exclusions, crossing muscles and blend weights. Check each region alone and with its neighbours at maximum flexion.
2. Settle, solve and bake all 96 Stroll frames plus the loop boundary. Check Travel on and off, nonsequential scrubbing, the deep crouch and the long reach. Rerun the edit and rebuild test and restore the approved sequence.
3. Inspect the evaluated stack for double deformation. Ensure groom, pads, claws, face and tail retain their controls. Save and reopen the standalone character. Record build inputs, solve time, memory, bake size and actual playback performance.

## Acceptance

Every region meets the limits from 12 on the combined solve. Reject seam pops, invalid drivers, inter-region breakthrough or stale playback. Supply a fixed candidate revision, settings and named verification views for 18. Keep the reel unchanged until independent review passes.

## Failed check

Supervisor at `babb6997`. Early 192 Hz replay found 0.332 minor stretch on 41239,36410,41198 at 15.875 even though the bounding keys were 0.538 and 0.527. Trace the ventral transition at X −0.098, Y −0.307, Z 1.218 including 14.625. Recheck the whole trajectory after fixing the interface.

## Verification

The live character has one `Tissue | Body` control. At 24 fps the walk uses 385 quarter-frame poses and the measured interleaved rig transforms. Root translation enters the final position once. The last modifier replaces absolute positions on 23,917 IDs. Existing modifiers provide the exposed boundary values and the untouched regions. They do not add another muscle deformation after transfer. Each shoulder owns its arm muscles, 16 owns the axial sheets and 15 owns the leg groups on both sides. A single set of 25 rigid supports and 40 muscles defines the clearance of 24,426 shared fat columns.

### Rig and interaction

The front, back and underside seams relax in material coordinates. The [underside review](005-17-underside-1080p.mp4) and [tracked triangle](17-tracked.csv) show why 16 was reopened. Contact inside each region is solved with pressure feedback. No extra inter-region impulse was needed. Reject a crossing between regions instead of projecting a muscle after its force solve. The [deep check](17-deep.csv) independently tested triangle contact, swept intervals, volume extrema and midpoints. The [column test](17-columns.csv) uses the joined surface including the 947 fixed vertices evaluated on the upstream stack at half steps. Maximum physical fat drift 0.01017% at 4.125. Minimum Jacobian 1.76 × 10⁻⁷ at 20.75. No crossing or penetration.

Before closing the loop, muscles, free skin, inner fat and joined skin differed by 0.00001180, 0.00006313, 0.00001254 and 0.00001228 BU. The last material sample uses the same positions as the first. [Velocities](17-speed.csv) are finite differences. [Deep closure](17-seam.csv) shows a 0.001216 BU/s difference in incoming velocities due to settling. The change across adjacent steps at 1 was 1.30645 BU/s compared with 1.27341 and 1.23011 at 33 and 65. The prescribed motion retains its original linear key reversals. The walk tests use all 96 frames because individual strides differ.

### Off-walk checks

The [range study](005-17-range-1080p.mp4) uses the same embedded regional solvers, join and transfer in memory. Start the test from frame 38 before suspending Stroll to keep the separate paw controls fixed. Use [static balance](17-starts.csv) at the initial pose, then 96 Hz dynamics from pose 0 through 32 and a one-second hold. This removes spurious motion from incomplete warm-up. These are open trajectories. The [recovery test](17-settled-hold.csv) still measures 0.244 mm residual skin displacement in crouch and up to 0.134 mm in reach at the end of the hold. Peak [second difference](17-study-hold.csv) during recovery was 0.076 mm.

[675 keys](17-study-keys.csv) and [672 intervals](17-studies.csv) cover crouch and both reaches. Worst local volume error 4.4474%, whole 0.04128%, active fibre ratio 1.964, tendon extension 3.201%, interpolated attachment drift 0.000294 BU and maximum residual 9.9998 × 10⁻⁶ N. [1,347 surface observations](17-range.csv) cleared all intersections, with peak fat drift 0.00362%. Sliding stretch 0.5467 to 1.932, joined 0.42346 to 1.859. The [single transition triangle](17-transfer.csv) below 0.45 follows the same motion as the separate arm. The [isolated hind check](17-crouch-isolated.csv) retained pad positions. On the [right neck patch](17-cervical-ids.npz) the [fold angle](17-cervical.csv) reached 25.13 degrees at 18, down from 28.11 on the arm alone.

### Rebuild and playback

Use Alt-P on `Tissue Rebuild` after keying the rig or adjusting Activation. Check the Status and Valid properties. Playback zero shows the original stack. The guard checks key times and values, pose transforms, time scale and activation. Rebuild explicitly after editing source texts, rest data, constraints or interpolation handles. Keep the loop boundary consistent and the shoulder to wrist span between 0.03 and 1.31 BU. The optional `Tissue Restore` command requires an earlier bank and the corresponding keys.

[Live build](17-build.txt) took 3,135.62 s including 2,936.13 s solving. Peak Blender process 6,686,964 KiB includes earlier work. Inputs 144,836,395 bytes, layer data 741,781,810 bytes, surface samples 110,496,540 bytes. The saved file is about 1,021 MiB. On the reopened walk, [four-thread frame evaluation](17-speed.txt) over all 96 poses measured 2.32 fps with the four grooms visible and 3.22 fps with them hidden during concurrent verification. This is slower than real time. The videos use the authored 24 fps.

The [reopened input digest](17-digest.txt) matched `e8c161bbc074d7e338040ecc9ec93d6c0bb81e99d631c67e9b8980a5d3256d41`. Changing Front.L X at 35 from 0.222 to 0.230 BU invalidated the entire result including 54.25. [Rebuilding 13 samples](17-edit.txt) from 33.5 to 36.5 with the preceding state took 113.67 s. [Reopening the edit](17-reopenedit.txt) confirmed peak change 0.008086 BU, peak local volume error 3.71% and no penetration. Restored the original key, action and full walk, removed the temporary bank, then saved and reopened again. The active bank has no external data dependencies.

The [binding and isolation check](17-groom.txt) matched the 1,920 pad records and all four groom maps. Replacing the old infraspinatus driver with a full sweep produced 0.03705 BU upstream movement and none on the solved vertices. [Nonsequential samples](17-scrub.csv) include both Travel settings, the wrap and late cuts through 360. Unowned vertices reproduced the original positions exactly and scrubbing was repeatable. For 18 use the accepted 17 revision and the 01 left, right and front cameras, with and without coat. Check the underside, the thigh from the side and the bilateral cutaway as well.
