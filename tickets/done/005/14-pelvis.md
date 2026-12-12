# 005.14 Fit the pelvis and hind joints

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [12](12-stride.md)

Deliver rigid pelvic and hindlimb supports, joint paths and attachment landmarks on both sides. Agree with 16 on the interface between pelvis and spine before fitting.

1. Fit pelvis, femora, lower leg and hock supports. Identify the hip, knee and hock centres, contact surfaces and tendon routing landmarks. Fit the existing control trajectories without changing the plants.
2. Move hip, knee and hock independently. Check clearance, transform rigidity and joint alignment. Replay the marked [hind leg pose](hind-leg.png), Stroll and the crouch.
3. Provide the attachment and motion data for 15. Compare the hind paw trajectory with 01 and verify the [004 print constraint](../../done/004/ticket.md#acceptance).

## Acceptance

Show the rigid chain through maximum flexion and extension on both sides. Report worst separation and clearance, rigid distance changes and hind print offsets. Reject discontinuous joints or a changed toe release. Keep all thigh and calf deformation in 15.

## Failed check

Anatomy at `7aecb2ea`. The first print test averaged five pad centres at first contact on 17 and 43. Unsupported pads have no floor samples, so that comparison produced a nonfinite distance. All 1,920 pad records matched 01. Repeat using the five loaded centres at the same stance phase as 01.

## Verification

In the Outliner enable `Tissue | 14 Hind bones` in the view layer. The nine solids follow the existing rig. Thigh and Heel set the span, Shin selects the bend plane and the two rest lengths determine the knee. The tibia and fibula share one transform. The calcaneus is part of the hock. Travel is applied once. See `Tissue / pelvis.py` for `geometry()`, `transforms(rig)`, `sample(names,T,head)` and the attachment and routing IDs in `landmark_ids()` and `footprints()`. The sacral plate at Y = 0.57 BU faces the spine. Named vertex groups expose the attachment footprints.

[Joint tests](14-joints.csv) cover 769 Stroll samples and 113 samples entering the crouch at 192 Hz. No intersections in the combined chain or isolated hip, knee and hock sweeps. Hip gap 0.003018 to 0.003611 BU with the minimum at 1.875 on the right, knee 0.004177 to 0.004413 and hock 0.005217 to 0.005730. Maximum Stroll edge drift 5.64 × 10⁻¹⁶ BU. Left knee flexion ranged from 52.06 degrees at 27 to 101.46 at 4.375. Right peak 100.92 at 20.25. Both reached 112.46 in the crouch at pose 14. [Cover](14-cover.csv) checks every bone vertex and tests intersections with the upstream skin every quarter frame. Closest vertex was on the left tibia at frame 2, 0.01463 BU inside. Repeat on the joined surface in 17.

The [reopened test](14-reopen.txt) compares the native display with the solver in 283 poses. Worst vertex error 0.00000220 BU or less. All 1,920 pad records matched 01 exactly. Two and three supports each occur on 48 frames. The central pair on the right rear stayed planted through 46 and released at 47. The [five paired prints](14-prints.csv) use all pad centres six frames into stance, including the last hind sample at 97. Worst mean offset 0.001831 BU from 55 to 81. Maximum control offset 0.01198245 BU at touchdown. At mid-stance the unchanged nominal 0.012 BU measures 0.012000084 in single precision.

The [1080p study](005-14-pelvis-1080p.mp4) shows both sides and the rear from 27 to 59 and the deep crouch at speed, then at quarter speed. Compare the marked swing with [34](14-swing.png) and 37. The side views show the knee tracking forward and the heel rising as the paw leaves the ground. The crouch uses the same descent in reverse for the return. The display is a rigid proxy for joint alignment. Thigh and calf tissue follow in 15.
