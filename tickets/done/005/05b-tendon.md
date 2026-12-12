# 005.05b Check tendon convergence

[Board](ticket.md#dispatch-board) · Split from [the fitted pair](05-pair.md)

At frame 41 on the first fit, subdividing each tetrahedron into eight exposed 28.29% volume loss in the long head at the olecranon. Element 1866 came from 233. The longest tendon fibre stretched 37.29%. Tightening the free residual to 0.00001 N reproduced the failure. The lateral head lost 17.47% in element 1845.

Distinguish a poor attachment or mesh from a material or optimization problem. Compare both resolutions at the same pose. Check tendon extension and element volumes after correction. Retain the rigid attachment footprints and repeat any affected solver tests before accepting the pair for 06.

## Verification

The [first comparison](05b-first.csv) reproduced the loss with both contact and activation disabled. A stiffer tendon alone left two different shapes depending on the starting pose. The revised fit moves two distal sections, aligns the terminal fibres with the long tendon centreline and grades bulk stiffness from 2 MPa in the belly through 6 and 18 to 60 MPa at the tendon. The tendon axial modulus is 24 MPa. These are model choices. A uniform predictor initializes each independent pose. The active material and contact solver are unchanged.

Reopened the embedded `check_tendon` module and repeated the [56 tests](05b-convergence.csv). Direct, forward, reverse and half-frame solves cover 37 through 46, with seven additional refined poses. At 41, going from 240 to 1,920 elements per head changes peak long tendon extension from 4.535% to 4.936% and lateral from 3.234% to 3.702%. The long head centre moved 0.01098 BU relative to the ulna from 39 to 40 and 0.00716 from 43 to 44. Checking 45 to 47 every 1/8 frame resolves the rapid release into steps no larger than 0.00521 BU.

Worst local loss was 6.370% on the lateral head at 41. Whole error peaked at 0.04138% at 40.5. No inverted elements, crossings, containment, anchor drift or penetration. Linear swept checks covered the coarse sequences. The largest forward versus reverse centre difference was 0.001573 BU at 39. Refinement moved the centre by 0.00756 BU on average and 0.01029 BU at worst, also at 39. At 41 long and lateral origin reactions changed from 0.708 and 0.358 N to 0.629 and 0.316 N. Allow for that discretization error in 06.

## Failed check

Solver at `98aabacc`. At frame 38, half-frame continuation still displaced lateral vertex 69 by 0.0173 BU and 57 by 0.0211 BU. A refined mesh repeated the switch. Altering the lateral route shifted the problem to 35. Keep the footprints and geometry fixed and test the lateral insertion shear modulus independently.

## Failed check

Solver at `98aabacc`. With only the terminal section at 288 kPa shear, lateral vertex 62 still moves 0.00631 BU in 1/128 frame near 38.875. Reject the coarse solution. Recheck both distal sections with shear increasing toward the insertion and compare against subdivision.

## Verification

The new lateral tendon uses 288 and 576 kPa shear in its two distal sections, grading toward a rigid insertion. This is a material assumption. Rest geometry, fibres and attachments are unchanged. Repeated [05's fits](05-pair.md) and reopened the live save for [56 new checks](05b-graded.csv). These supersede the first results above.

At 41, subdivision changed maximum tendon extension from 4.435% to 4.899% on the long head and 1.588% to 2.715% on the lateral head. Origin reaction magnitudes changed from 0.704 to 0.629 N and 0.388 to 0.351 N. The worst local change was +6.609% at 41 on the refined lateral head, with 0.02972% maximum whole error at 41 on the coarse lateral head. No crossings, sweep flags, inverted elements, penetration or attachment drift.

The long distal centre differed by at most 0.00000233 BU across solve directions at 40 and by 0.01042 BU across resolutions at 39. In a separate half-frame forward and reverse comparison, peak lateral surface disagreement was 0.00001146 BU at 39.5. At eighth-frame spacing through 33 to 47 the largest lateral distal step in ulna space was 0.003305 BU at 46. Repeat the interpolated playback check and measure contact load sensitivity in 06.

## Failed check

Anatomy at `1406c752`. Full-resolution isolated elbow motion exposed two branches at 36.875. Forward and independent fits at 240 elements gave 6.0442% long tendon extension, reverse gave 3.479%. Their vertex positions differed by 0.01675 BU. On subdivision the forward fit reached 8.7989% at 37. The same issue occurred on the pair alone. Retest the tensile response and smoothness before accepting 06 again.

## Failed check

Anatomy at `1406c752`. Increasing long insertion shear alone moved the branch switch to another elbow angle. At 45.25, the nonlinear tensile trial still gave a 0.01007 BU directional difference. The strain gradient trial removed it in isolated motion but reached 6.20883% tendon stretch at 41 in refined Stroll. Coarse continuation at 39.5 displaced the distal centre by 0.01651 BU. A separate forced lateral test at 40 also exposed 7.3395% volume loss at element 1845 on the prior pair. Retest the terminal section, its bulk stiffness and both loading paths.

## Failed check

Anatomy at `1406c752`. The graded strain-gradient trial passed the numerical bounds. Eighth-frame checks revealed directional dependence at 37.375 on the coarse isolated elbow (0.008970 BU) and 45.125 with subdivision (0.006552 BU). Retest with the same footprints and a smoother bend in the last mobile ring.

## Verification

Reopened the [revised fit](005-05b-fit-1080p.mp4) for [105 attachment checks](05b-refit.csv) and [56 convergence checks](05b-refit-convergence.csv). These results supersede the earlier fit. The mobile section before the olecranon moved 0.007 BU along local negative Z and widened slightly. Both attachment footprints stay fixed. Long tendon shear is now 54 kPa proximally and 36 then 144 kPa distally. Its tensile modulus is 48 MPa. Lateral terminal bulk stiffness rose to 90 MPa. These are fitted material assumptions. No extra gradient energy is needed.

At 41, subdivision changed tendon extension from 2.189% to 3.332% on the long head and 1.688% to 2.871% on the lateral head. Origin loads changed from 0.732 and 0.401 N to 0.628 and 0.356 N. Across these Stroll tests the long head lost at most 5.963% locally at 38. The largest whole error was 0.02945% on the lateral head at 41. No attachment error, crossings, inversion, containment or penetration.

[748 trajectory checks](05b-flexion.csv) cover 34 through 48. The stride and active elbow use eighth frames on the coarse mesh. Refined elbow and passive paths use quarter frames with extra refined active sweeps at eighth frames near 37 and 45. Maximum isolated extension was 5.400% at 41. Whole error peaked at 0.07193% there under passive flexion. Peak directional differences were 0.0000597 BU for Stroll at 39.125, 0.0000140 BU at 38.625 for isolated flexion and 0.0000021 BU at 39 for refined flexion. All midpoints remained within the volume bounds. No linear sweep alerts. Repeat the fixed and moving contact tests in 06.
