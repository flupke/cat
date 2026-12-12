# 005.06 Prove two-way pressure on Pepper

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [03](03-solid.md), [04](04-contact.md), [05](05-pair.md)

First supervisor decision. Integrate the fitted pair, active material and contact solver in the live character. Leave the existing coat deformation available for comparison.

1. Run the accepted blade and elbow paths separately, then settle and run 27 through 59 together. Compare contact disabled and enabled with identical muscle inputs. Keep the disabled failure case out of normal playback.
2. At one fixed pose vary activation of A alone and measure B, then reverse roles. Include a separated or contact-disabled control to isolate motion transmitted through contact. Record surface displacement relative to the bones, contact depth and reaction on both sides.
3. Reduce the step and refine the elements independently. Compare repeat runs to estimate numerical noise. Report peak errors, convergence, solve time and memory. Record provisional bounds with units for the shoulder study.

## Acceptance

Pass only if each muscle displaces its neighbour beyond the measured noise through contact, both can slide and release, and no inverted elements, breakthrough or unstable rebound appear in the sampled motion. Link a 1080p cutaway and a measurement table. On failure identify the first failing layer in 02 through 05 and hold the layering work.

## Failed check

Supervisor at `98aabacc`. Independent initial guesses passed reciprocal pressure at fixed frame 40 but failed in motion. At 35.375, lateral head vertex 69 jumped 0.020522 BU over 1/8 frame and the interpolated local volume ratio dropped to 0.925816. With continuation from the preceding pose the largest movement was 0.002466 BU and minimum ratio 0.983344. The higher energy solution was switching branches. Reject this playback. Recheck the 05 initialization, both crossing points and the pressure comparison. Hold 08 through 12.

## Verification

**Pass for layering.** The [cutaway](005-06-pressure-1080p.mp4) compares contact off and on, then isolates [long drive](005-06-pressure-1080p.mp4#t=9.17) and [lateral drive](005-06-pressure-1080p.mp4#t=15.50). The arrows magnify projected movement 250 times. The numbers use 3D surface motion. The old skin and coat still play normally. Reveal the 06 pressure collection to inspect both heads at this checkpoint.

With the bones fixed at 40, increasing long activation from 0.04 to 0.48 moved lateral vertex 52 by 0.0013585 BU. Increasing lateral activation from 0.03 to 0.48 moved long vertex 48 by 0.0036775 BU. Disabled controls moved by at most 0.00000036 BU and returning to the original drive repeated exactly. [Both reaction vectors](06-fixed.csv) are equal and opposite. [Independent solves](06-pressure.csv) with 1,920 instead of 240 tetrahedra per head still moved the receivers by 0.000921 and 0.001353 BU, with disabled response below 0.00000068 BU. Peak walking force changed from 0.09533 to 0.04578 N at 40, so the magnitude remains mesh sensitive. Do not treat it as a calibrated physiological force.

[542 independent tests](06-solves.csv) include isolated blade and elbow paths, passive controls, full stride, refinement and repeats. Isolated blade glide did not engage the pair. Elbow flexion alone produced contact at 37 through 45. Disabling collisions let the long head enter the ribs and the two heads overlap each other. Worst disabled depth at 24 Hz was 0.01808 BU at 40. [Interval checks](06-intervals.csv) rejected 24 Hz interpolation against the moving ulna at 38.5 and 39.5. At 48 Hz the midpoints cleared, with 0.00156 BU attachment drift. [Continuing forward and backward](06-paths.tsv) reduced dependence on initial guesses. At 39.5 contact feature selection still affects [residuals](06-sensitivity.tsv) below the working tolerance.

The live [stride](06-stride.csv) settled at 26 and 26.5 then used 84 samples through 59, at least 48 Hz with additional keys for attachment accuracy. Contact ran from 34.5 through 45.75. Pressure-weighted tangential slip averaged 0.00244 BU per contacting interval and summed to 0.08783 BU. The activated solves took 32.45 s for the stride and 66.41 s for 37 stationary samples, excluding capture, controls and audit. Peak live process RSS was 6,686,964 KiB. Independent direct tests took 246.62 s of solver time and peaked at 1,165,676 KiB per process.

[Reopened playback](06-playback.csv) sampled 257 times every eighth frame. Maximum coordinate difference was 0.000000185 BU at 50.75, attachment drift 0.000452 BU at 43.25 and whole volume drift 0.0731% at 27.25. No intersections, containment, degenerate faces, inversions or linear sweep alerts. The refined local error peaked at 6.609% at 41. Passive elbow tendon stretch peaked at 5.602% at 37. These checks cover sampled rigid motion and linear sweeps between samples.

**Provisional shoulder limits.** Round the observed volume extrema outward to 7% per element and 0.1% per muscle. Limit tendon extension to 6%, attachment drift to 0.0005 BU in playback and 0.000001 BU at solves. Require zero penetration, inversions or crossings, with a 0.002 BU clearance margin, 1,800 N/m stiffness and 0.00001 N free residual for the pair. Use the graded pair from 05b. Recheck all limits on the combined shoulder before expansion.

## Failed refinement check

Supervisor at `1406c752`. The expanded isolated elbow test from 08 exposed a [long tendon error](05b-tendon.md) above 6% after refinement. Reopen the first checkpoint and hold 08 through 12. Invalidate the pressure fixture and retest the affected components and combined motion with the revised material.

## Verification

**Pass for layering after the isolated flexion correction.** This [replacement cutaway](005-06-refit-1080p.mp4) uses the [new anatomy](05b-tendon.md). The old proofs above record the rejected revision. The rebuilt hidden inspection meshes are available in the 06 collection. They do not drive the coat.

In the [37 stationary tests](06b-fixed.csv) at 40, driving the long head displaced lateral vertex 40 by 0.001419 BU. Driving the lateral head moved long vertex 50 by 0.004303 BU. Disabled controls at those drives moved by 0.00000010 and 0.00000077 BU. Both baseline returns repeated exactly. At 1,920 elements per head the [independent responses](06b-pressure.csv) were 0.001247 and 0.001431 BU. These clear numerical noise at both resolutions. The reaction vectors sum to zero. A 4,800 iteration ceiling permits convergence without relaxing the residual tolerance.

**Resolution limits.** Peak walking force changes from 0.08048 to 0.03988 N. Driving the long head alone to 0.48 changes force from 0.08048 to 0.07444 N on the coarse mesh, but from 0.03988 to 0.04431 N after subdivision. Comparing [displacement vectors at matching surface IDs](06b-transfer.csv) gives a cosine of 0.362 for the lateral receiver and 0.964 for the long receiver. The [fine drive sweep](06b-drive.csv) from 0.27 to 0.40 and back in 0.005 steps shows contact feature switching. Peak path difference was 0.000741 BU at 0.305. Use the model for reciprocal displacement and sliding. Its force calibration and exact response to drive remain uncertain.

[Direct solves](06b-solves.csv) and [interval checks](06b-intervals.csv) reject 24 Hz playback at 38.5 and 39.5 against the ulna on both meshes. Disabling contact gives up to 0.01560 BU depth at 40. At 48 Hz midpoints cleared, with up to 0.00156 BU attachment drift. [Forward and reverse paths](06b-paths.tsv) and the [residual check at 0.00001 N](06b-sensitivity.tsv) complement the independent initializations. All 542 direct tests converged, including 24 and 48 Hz, the passive controls and isolated blade and elbow motion. Enabled local volume error peaked at 5.963% on the refined long head at 38. Direct runs consumed 230.69 solver seconds, peak RSS 1,193,920 KiB per process.

The [84-key stride](06b-stride.csv) settled from 26 with contact from 35.5 through 45.25. Tangential slip averaged 0.00239 BU and peaked at 0.00362 BU per contacting interval at 41.5. The enabled solves took 27.84 s for the walk and 31.43 s for the stationary test, excluding controls and audit. Peak live RSS was 6,686,964 KiB. [257 reopened playback checks](06b-playback.csv) at eighth frames measured 0.000452 BU peak anchor drift at 43.25 and 0.000000191 BU coordinate error at 46.875. Maximum local error was 4.746% at 41.25 and whole error was 0.07273% at 27.25. Zero penetration, self-crossings, sweep alerts, containment, degenerate faces or inversions. Keep the 06 limits above through the shoulder trial.

The last six [sensitivity trials](06b-sensitivity.tsv) deliberately tightened 0.00001 N to 0.000001 N and 0.0000001 N. At 39.5 only one starting state reached the first tighter threshold and none reached the second. The largest of those six residuals was 0.00000314 N. The previously accepted criterion holds. Do not infer higher precision.
