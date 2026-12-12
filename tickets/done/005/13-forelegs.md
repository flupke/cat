# 005.13 Complete both forelimbs

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [12](12-stride.md)

Deliver the opposite shoulder and both forelimbs from elbow to wrist. Use 12’s accepted left upper arm as the reference. Keep 004’s paws and their Load controls.

1. Fit the right rigid segments, sling, attachment regions and soft layers to their own landmarks. Use right-side Stroll motion and activation timing. Check orientation and signed volumes after reflection.
2. Extend both arms with the forearm volumes and tendon paths needed to reach the wrist boundary. Check joint clearance, compression and the transition to existing paw deformation.
3. Compare left and right at matched [gait events](../../done/003/ticket.md#verification), including asymmetric reach. Send chest and wrist boundary IDs to 17.

## Acceptance

Both shoulders meet 12’s limits, folds release independently and neither arm changes paw contacts, toe roll or groom attachment. Record side-specific extrema and overlay the wrist transition in stance and swing. Leave trunk ownership to 16.

## Failed check

Solver at `7aecb2ea`. Closing the first approach pass directly from 96.75 to 1 would compress right pectoral element 68 by 9.2535% at 96.8753, above the 7% limit. Settle the tissue over the full 96 frames before closing. In the first right surface trial triangle 41170,41205,41055 reversed in the medial fold at 19. Check signed orientation on the actual 18.75 to 19 path after correcting medial adhesion. Check the forearm caps under flexion too.

## Interpolated volume check

Solver at `7aecb2ea`. The first sleeve passed on keys but the left wrist extensor lost 0.10350044% of its volume at 39.875575. Endpoint losses were 0.03434% and 0.03550%. The radius alone loses 0.07597% when interpolating its vertices linearly across this interval. Keep 12's 0.1% bound on the actual volume and repeat the interval extrema and contact tests after the correction.

## Verification

Enable the 02 and 13 shoulder collections together. There is one rib cage. The right plates follow the right rig, using reflection in the sagittal plane to express the loads in the validated left frame. On export reverse the triangle and tetrahedron winding. Fit the right skin to its own vertex IDs. [Native supports](13-rig.txt) on both sides agree with the simulated geometry within 0.00000104 BU, worst at 58.25, including checks with Travel on and off at 96 Hz.

Each side adds wrist extensors, ulnar flexors and digital extensor and flexor groups. Stiff terminal spans run to the wrist. The existing paw controls continue the motion beyond that boundary. The radial sleeve applies equal and opposite pressure at moving forearm samples. In `Tissue / antebrachium.py`, the stress curves are estimates phased to touchdown. `Tissue / forelegs.py` supplies `Arm(side)`, `topology()`, `initial`, `restore` and `step` for 17. Use `columns=False` only when reconstructing the joined physical layer. Retain the output skin, exchange and solid states. 6,149 left and 6,164 right addressing IDs include the unweighted boundary.

The [1080p matched events](005-13-forelegs-1080p.mp4) place left 27 beside right 11. The upper fold opens as the paw swings through. The carpus bends without a step in the silhouette. [Neutral sections](13-neutral.csv) at 0.77 and 0.82 BU height recovered the missing forearm fill. Left posterior edge differences fell to 0.39 and 0.24 mm. [Left reach and crouch](13-range-L.csv) and [right reach and crouch](13-range-R.csv) check 258 distal solves per side with 13 joined samples per motion per side. Peak interpolated drift 0.000286 BU and tendon extension 1.42%. No changed paw positions or crossings.

### Independent volume and contact checks

Run the shoulder in its ipsilateral frame with the actual rig and a 16-frame shift in the right activation. [Left state history](13-upper-L.csv) and [right state history](13-upper-R.csv) were built at 96 Hz with 192 Hz midpoint checks. The `half_anchor` and `half_local` fields measure the interval just before the named frame. Peak midpoint attachment drift 0.00044827 BU on the left at 46.875, 0.00043620 on the right at 30.875. Maximum active fibre ratios 2.069 at 48 and 2.118 at 32. Muscle positions at 1 and 97 agreed within 0.00000238 and 0.00000402 BU respectively. A further pass varied by up to 0.00223 BU near 87 and 0.00210 BU near 39.5 during release. The equilibrium remains sensitive to prior motion. Use the same initial conditions for comparisons.

For each element the determinant of its deformation gradient along linear playback is cubic. Find the roots of its derivative on the interval and test both endpoints. Repeat on the volume-weighted coefficients for each muscle, including the direct wrap from 96.75 to 1. [Method](13-volume.py), [left upper](13-upper-volume-L.csv) and [right upper](13-upper-volume-R.csv) in ipsilateral solve space. Peak local magnitudes 4.700% and 4.768% in lateral triceps element 128 at 40.879 and 24.884. Whole maxima 0.06084% in left deltoids at 40.119 and 0.06026% in right latissimus at 49.874.

With doubled wrist extensor bulk resistance the peak forearm loss at 39.875 dropped below 0.08861% even for the most compressed group, the digital extensor. Worst right magnitude 0.08613% at 23.875. [Left](13-forearm-L.csv) and [right](13-forearm-R.csv) include 770 intervals total, each with a fresh midpoint intersection check against the upper groups and rigid anatomy plus swept tests on both halves. No crossings, maximum midpoint anchor drift 0.000412 BU. [Left](13-lower-L.csv) and [right](13-lower-R.csv) solved keys show peak local error 3.293%, tendon extension 1.417%, fibre ratio 1.440 and force residual below 0.000004 N. Endpoint coordinate differences below 0.000000053 BU.

### Surface and render transfer

At right 19 the medial attachment keeps the fold open to sliding. At 26 the edge 55197 to 55262 compressed to 33.27% of rest length in the original carpus. Extending compliance to the 0.438 BU ring lifted the adjacent triangle's minimum principal ratio from 0.278 originally to 0.459. The [left](13-certificate-L.csv) and [right](13-certificate-R.csv) interval tests include every partially transferred face up to the axial handoff at Y 0.02. Minimum sampled principal values 0.44786 and 0.42029, area ratios at least 0.42228 and 0.44178 respectively. The untouched paw beyond the transfer retains its original compression. In the posterior overlap the standalone right calculation includes an unsolved hind triangle at 79 with 0.292 minor stretch. Check the combined ownership in 15 to 17.

See [left keys](13-measure-L.csv), [right keys](13-measure-R.csv), [left interpolation](13-midpoints-L.csv) and [right interpolation](13-midpoints-R.csv). Minimum open stretch 0.45626 at 20.625 right. Peak interpolated fat volume drift 0.04386% at 4.125 left. [Left closure](13-seam-L.csv) and [right closure](13-seam-R.csv) stayed within 0.000006 BU at the join. Against the [accepted shoulder](13-compare-final.csv), maximum marked point difference 0.00221 BU at 40. Retained area reached 91.10% at 34 and 90.42% at 37.

After reopening, repeated twelve [left](13-reopen-L.csv) and twelve [right](13-reopen-R.csv) loaded steps, including the wrist corrections. Maximum joined discrepancy 0.00000269 BU at 63 left. Using both outputs through 07's Geometry Nodes transfer in memory, the [binding check](13-groom.txt) reproduced all 1,920 pad records with Travel on. All four root maps matched. Maximum groom error 0.000000477 BU across 19 sampled poses. The saved playback still shows the 12 reference until the complete body replaces it in 17.

The [continuous signed orientation check](13-orientation.csv) found a minimum Bernstein ratio of 0.98033 on right medial face 41055,41205,41170 at 4.75. The turn from 18.75 to 19 was 2.55 degrees. Lower bounds over transferred anterior skin were 0.76039 left and 0.79611 right.
