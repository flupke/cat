# 005.15 Build the thigh and lower leg layers

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [14](14-pelvis.md)

Deliver the soft layers from pelvis to hock on both sides. Own the leg side of the flank boundary shared with 16.

1. Use [the thigh references](ticket.md#fit-the-anatomy) to fit gluteals, quadriceps, broad biceps femoris and the lower leg groups. Define stiff tendon paths and independently driven fibres. Explain any grouping.
2. Add fascia, fat and skin using the shoulder interfaces. Test thigh against flank, knee flexion and hock compression separately before combining. Inspect [the marked contour](hind-leg.png) with and without fur.
3. Replay stance, lift and swing for each side and a deep crouch. Track the frozen thigh and adjacent flank samples. Supply boundary data and inter-region contact pairs for 17.

## Acceptance

The thigh keeps a continuous transition to the rump without a hollow, pinching at the boundary or individual muscle outlines stamped into the fur. Compare matched contour sections, strain and volume extrema against 01 and 12. Preserve hock timing, planted prints and heel lift.

## Failed check

Anatomy at `2e83a340`. Gluteal tendon extension of 17.2% at 29.5 fell to 1.0% with revised terminal resistance. The following test found six biceps femoris and fibular head crossings at 42 left and 58 right, plus 85 quadriceps and oblique triangle pairs at 27. Correct routing and contact at both boundaries before repeating the motion.

## Failed check

Anatomy at `2e83a340`. The guided patellar path resolved the earlier quadriceps crossings during the crouch. In the 96 Hz walk, biceps femoris element 77 near the fibula still lost 7.76% of its volume between 38.25 and 38.5 and in the opposite leg between 54.25 and 54.5. Both endpoints were within 3.2%. Retest the attachment and the complete interpolation after correcting the local shear.

## Failed check

Anatomy at `2e83a340`. The first 96-frame pass after the 32-frame warm-up had 0.000663 BU muscle and 0.000465 BU skin closure errors. Repeat using the complete 96-frame history at 96.75 before checking 1 against 97. The closest volume margin is now the hind leg at 7.5 with 0.09656% whole error.

## Verification

Use the embedded `hindlegs.Hind` with `pelvis.IDS` in order. The 12 closed groups have 708 nodes and 1,272 tetrahedra under a 12,313-point sheet. The gluteals share a hip extensor sheet, the vasti share the quadriceps path over the patella and the medial adductors provide the opposing surface. Broad biceps femoris ends on the tibial fascia. Gastrocnemius loads the calcaneus. The anterior tibial group models the shin belly only. Distal digit control remains with the rig. Each group has separate estimated activation with a 16-frame shift across sides. See [boundary IDs](15-region.npz) and [isolated hip, knee and hock tests](15-isolated.csv), with joint numbers 0, 1 and 2 respectively.

Grading the biceps transition cleared the fibular shear failure. [Calf comparison](15-calf.csv) compares 96 Hz playback to a 192 Hz direct step. Increasing shear resistance in the last two segments toward the heel by √1.5 and 1.5 reduced the 27.36 degree turn to 4.60 degrees. At 50.375 the least stiffness along the interpolated calf went from −618 to +13.1 N/m. Surface disagreement dropped below 0.0034 mm.

Settle over the complete walk before measuring it. [Loop check](15-loop.txt) found 0.00001180 BU muscle and 0.00001230 BU skin drift from 1 to 97. [769 walk samples](15-walk.csv) and [exact cubic extrema](15-intervals.csv) over 385 intervals per side including the wrap had zero crossings or swept alerts. Maximum local error 4.5079% at 75, whole error 0.09744% at 6.87515 in left gastrocnemius. This leaves only 0.00256 percentage points of margin. Maximum midpoint anchor error 0.00030435 BU, tendon extension 2.801%, active fibre ratio 1.8731 and residual 0.000004 N. [Reopened steps](15-reopen.txt) reproduced all 16 deep poses exactly. Triangle 11527,11535,11528 is fully owned. Its minor stretch reached 0.54824 at 15, up from 0.292.

[Deep crouch](15-crouch.csv) reached 4.4474% local and 0.02585% whole volume error through 257 samples. An extra [direct wrap to the start](15-crouch-wrap.csv) reached 0.04695% whole. The [crouch skin](15-crouch-skin.csv) stayed between 0.5507 and 1.614 in principal stretch with zero pad displacement. The [flank in crouch](15-flank-crouch.csv) remained clear with the adjacent 16 and 13 surfaces.

[Walk skin](15-walk-skin.csv) over 27 to 59 retained at least 82.26% of its reference thigh area versus 68.25% originally. Reference area at 27 changed from 0.86475 to 0.75210 BU². At 37 absolute area rose from 0.59545 to 0.61914 BU². Free stretch 0.4938 to 1.959, joined 0.4938 to 2.195 with minimum area ratio 0.559. Peak fat drift 0.01810% at 37.125, no penetration and zero pad displacement. The [flank with both adjoining surfaces](15-flank-walk.csv) reached 0.513 minimum stretch at 47. A [shared fat test with 16 alone](15-hip.txt) checked 18,281 points. Key rows give frame, volume error fraction, minimum thickness in BU and minimum inner to outer normal projection ratio. Midpoint rows give frame, volume error fraction and minimum signed column Jacobian. Maximum midpoint error 0.00989% at 37.125.

The [lateral section](15-sections.csv) is slimmer in motion. At 65% of femur length, the lateral offset at 43 changed from 30.63 to 22.52 mm. The [neutral check](15-neutral.csv) at the same left section gives 24.225 and 24.205 mm. All ten neutral offsets differ by less than 0.03 mm. The short fold against the belly releases on extension and the coat has no separate muscle imprints.

The [1080p hindlimb study](005-15-hindlimbs-1080p.mp4) isolates this region with the original groom. Compare the marked thigh and flank at normal and quarter speed, both sagittal sections and the deep crouch.

The first ticket copy was truncated during encoding. Review in 18 restored and decoded the complete 623-frame film. The saved character and numerical results are unchanged.
