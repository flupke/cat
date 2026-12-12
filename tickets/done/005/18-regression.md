# 005.18 Verify motion and contacts independently

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [17](17-body.md)

Independently verify [parent acceptance items 1 through 4](ticket.md#acceptance) in reopened Blender. Use the fixed candidate from 17 and the original measurements from 01. Report failures without editing the candidate.

1. Measure all 96 frames with Travel on. Check [the contact order](../../done/003/ticket.md#before-editing), pad placement, toe release, floor error and [004’s print and support results](../../done/004/ticket.md#verification). Enforce the 0.012 unit print limit. Check all pads, claws, drivers, four grooms and unaffected controls.
2. With Travel off and the motion settled, compare positions and velocities across 1 and 97. Use samples on both sides of the wrap. Inspect actual interpolated geometry at fractional frames, including quarter frames around contact transitions.
3. Compute the original patch areas, principal stretches, neighbouring strain and contact and volume diagnostics. Report the worst value, pose, region and bound for each. Check the extremes outside Stroll and investigate any failure of the 12 limits.
4. Review matched 1080p comparisons from front and both sides, bare and groomed, at full and quarter speed. Inspect the shoulder and thigh silhouettes, fold release, skin movement relative to muscle and blade, and the layer cutaway.

## Acceptance

Return a pass or a reproducer for each parent item, with candidate revision, numerical results, sample spacing and relative video links. A failed item reopens its owning row and requires a fresh candidate. Preserve the approved comparison videos for 19.

## Verification

Reviewed character `75c82524` against original `37673661`. Blender 5.2.3 LTS reopened the frozen files with automatic scripts disabled. The [character fingerprint](18-character.json) records the Stroll action, materials, groom bindings, embedded tools and active bank `e8c161bbc074`. The [control audit](18-summary.csv) and [film checks](18-film-audit.csv) came from a separate reviewer.

### 1. Motion and range

The [1920 × 1080 comparisons](005-18-comparison-1080p.mp4) use the six original camera and coat combinations. Each view starts in neutral, runs at 24 fps and holds each filmed pose for four frames at quarter speed. The six neutral shots agree to within one RGB level. At 37 the left fold curves back under the arm with a shadow inside. The [fold count](18-ridge.csv) above 30 degrees falls from 34 at 40 to five at 42 and zero at 43. The sternum lines at 53 soften by 57. In profile the raised thigh has a broad transition into the rump. No individual contracting head shows through the coat.

Rechecked the [crouch and both extended reaches](005-17-range-1080p.mp4) and [underside](005-17-underside-1080p.mp4). The right neck bend at pose 18 is visible but releases and the coat stays attached. The [18 independent replays](18-poses.csv) cover poses 0, 13.25, 14, 18, 32 and 56 for each path. The first restart assumed unit contact weight and differed by 0.00162 BU in crouch. Restoring the previous shoulder contact factor of 2 along with its state reduced the difference to below 0.00000033 BU on moving crouch poses. Across all starts including static balance the active surface reproduced within 0.00000339 BU. Local volume error peaked at 4.4474% during crouch at 14 and attachments at 0.000294 BU midway to reach pose 14. No penetration or sweep alerts.

### 2. Area and sliding

The [cutaway](005-18-layers-1080p.mp4) follows 25 rigid supports, 40 inferred muscle drives, fascia, fat and the same skin triangles. It clips the envelope along fixed material coordinates. The open edges show the extent of the simulation. The [tracking data](18-track.csv) use the mean of the same 200 triangle centres. From 27 carry that point with the blade or with the nearest long triceps triangle (41, 40, 49) using its rotation and the displacement of the original barycentric point. Maximum 3D separations were 37.61 mm at 40.75 and 18.93 mm at 48, at the assumed scale of 125 mm/BU.

| Frame | Area BU² | Retained | Original | Median major | Median minor |
| --- | ---: | ---: | ---: | ---: | ---: |
| 27 | 0.062209 | 100% | 100% | 1 | 1 |
| 34 | 0.056674 | 91.10% | 60.34% | 1.411 | 0.631 |
| 37 | 0.056248 | 90.42% | 54.24% | 1.497 | 0.588 |
| 43 | 0.058543 | 94.11% | 80.60% | 1.332 | 0.708 |

Each version uses its own 27. The minimum over 27 to 59 moved from 53.483% at 37.75 to 85.717% at 40.125. Absolute areas improved too. See [both stretches](18-strain.png), [distributions](18-distribution.png), [neighbours](18-neighbors.csv), [full walk](18-strain.csv) and [triangle values](18-triangles.npz). Some recovery comes from transverse stretch. Worst shares below 0.5 minor stretch dropped from 36.84% to 29.63% on the axilla, 2.47% to 1.66% on the chest, 19.67% to 11.18% on the flank and 30.66% to 20.36% on the thigh. The thigh starts smaller at 27 (0.75576 vs 0.86475 BU²), yet its area at 37 improved from 0.59545 to 0.61212 BU². Moderate compression spreads. Below 0.6 the chest peak rose from 12.84% to 19.52% and the flank from 60.50% to 70.96%.

### 3. Tissue limits

The [limit checks](18-limits.csv) passed. The [group audit](18-groups.csv) recomputes 5,376 element determinants per [quarter frame](18-keys.csv). [Continuous volume extrema](18-intervals.csv) reached 4.76795% locally in right lateral triceps element 128 at 24.88449 and 0.09744% whole loss in left gastrocnemius at 6.87515, below 7% and 0.1%. Active fibre ratio peaked at 2.11734 in right pectorals at 32 against 2.2. Tendon extension peaked at 2.84034% in left pectorals at 80 against 6%. Attachment drift reached 5.09 × 10⁻¹⁶ BU on keys and 0.00044827 BU on left long triceps at 46.875 against 0.000001 and 0.0005. Peak residual 9.9511 × 10⁻⁶ N at 6.25 against 10⁻⁵ N.

[770 swept checks](18-contact.csv) through 97.25 tested 29,000,191 edge pairs and 5,479,664 vertex to face pairs. They gave zero containment, crossings, depth or continuous collision alerts. [816 observations](18-fat.csv) including 43 close checks gave no skin, inner or cross-layer intersections. Fat volume drift reached 0.01017% at 4.125 against 0.05%. The [polynomial bound](18-prism.csv) over 811 sampled boundary chords is 0.01018%. Minimum Jacobian 1.759 × 10⁻⁷ at 20.75. Minimum thickness 0.0011984 BU at 92.75. The narrowest measured vertex clearance was 0.00000703 BU at 82.5 on left biceps femoris. [Inner clearance](18-narrow.csv) checked 8,984,135 candidate pairs with zero alerts over all 768 eighth-frame intervals with linearly interpolated muscle and fat, approximating the rigid motion by chords. [Free sheet](18-sheet.csv) stretch reached 0.45626 on the right at 20.625 and 2.05620 on the left at 6, within 0.45 to 2.2.

[Playback](18-playback.csv) sampled the actual mesh every eighth frame at 192 Hz. [48,488 active triangles](18-geometry.csv) against the full mesh gave zero crossings or flips. Joined principal stretch relative to rest was 0.41946 at the wrist at 24.875 to 2.20389 at the shoulder at 5.75. Minimum area ratio 0.42228 at 48. [153 extra samples](18-refined.csv) at 1/64 frame spacing near extrema put the minimum stretch at 0.41871 at 24.921875 and axilla retention at 85.716% at 40.09375 in this stride, 85.709% at 8.09375 overall. Limits 0.38 to 2.4 and above 0.4. The [14 exceptions](18-rings.csv) to the narrower free sheet bounds are on the joined mesh. See [extremes](18-extremes.csv) and [worst poses](18-worst.csv).

### 4. Stroll and the loop

All 385 quarter-frame poses with Travel on matched the original controls and pads. All 2,181 drivers remained valid. [Support](18-support.csv) split 48 frames each on two and three paws. Right hind, right front, left hind and left front land at 27, 33, 43 and 49 modulo 32. [Release](18-release.csv) lifts the main pad at +16 and outside toes by +18. Centre toes clear at +20. Peak measured [print offset](18-prints.csv) 0.001831 BU from 55 to 81 against 0.012. The nominal control offset retains the old float rounding. Floor error 9.23 × 10⁻⁸ BU at 20 and 0.00007435 at 74.25. [Stance excursion](18-slip.csv) reached 0.00039705 BU at whole frames and 0.00059230 at quarter frames, identical to the original.

All 22 pads stay attached and 18 claws stay inside. [Four bindings](18-roots.csv) and [919,486 roots](18-groom.csv) passed within 0.000000954 BU. The character opens with the viewport eye for `04 Groom` off to inspect bare skin. Enabling it gives identical strand coordinates. Render visibility stays on.

Travel off gives exact [position closure](18-wrap.csv) including strands at 1 and 97. At 1.25 vs 97.25 the solved domain repeats exactly. A legacy vertex outside it (53356) differs by 0.0000447 BU. [One-sided velocities](18-loop-velocity.csv) at 1/64 frame spacing reproduce the original 1.891064 BU/s peak difference on hind paw vertex 70731. RMS changes from 0.490871 to 0.490866 BU/s. Within the changed area the maximum rises from 1.15700 to 1.28447 BU/s. [Phase checks](18-phases.csv) show the same reversal at 33 and 65 with 1.25257 and 1.21087. The [largest reversal](18-velocity.csv) in this region occurs at 96 with 2.754 BU/s versus 2.722 and 2.694 at 32 and 64. The [leading outline](18-reversal.csv) at 96 differs from the adjacent eighth-frame midpoint by 2.58 pixels vs 2.63 originally. There is no separate wrap pop. Linear key velocities remain discontinuous. See [surface motion](18-motion.csv).

Accepted for 19 without any character change. The proof-only correction in 005.15 restored a truncated file and did not change the character hash. Use the reviewed bank unchanged in the reel.
