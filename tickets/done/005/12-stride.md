# 005.12 Accept one complete shoulder

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [08](08-shoulder.md), [09](09-fascia.md), [11](11-coat.md)

Second supervisor decision. Integrate the complete left shoulder from bone to coat in [Pepper.blend](../../../src/Pepper.blend). Use the [one-shoulder protocol](ticket.md#prove-the-method-on-one-shoulder).

1. Settle before 27. Run through 59, isolated blade and elbow tests, a deep crouch and a long reach. Repeat the fixed-pose reciprocal pressure test under the full envelope. Inspect each layer at the first visible defect.
2. Repeat with a smaller step and a finer mesh separately. Record observed changes and set justified limits for local and whole volume error, contact depth, drift, strain and seam motion before expansion. Record bake time, memory and file size.
3. Repeat 07’s edit, invalidate, rebuild and reopen test on the actual shoulder. Restore the approved walk. Repeat 01’s measurements on evaluated render skin, including adjacent patches and both stretch directions.
4. Review matched 1080p bare and groomed clips at 24 fps and quarter speed. Include a layer cutaway and a tracked skin patch. Inspect the chest from the front as well as both sides.

## Acceptance

Compare each run to its own frame 27. Require both ratios to improve on 01’s unrounded values (60.3% at 34 and 54.2% at 37) beyond measurement noise. Check absolute areas too, so shrinking the reference patch cannot pass the test. Reject a relocated pinch, a visible notch, a fold that fails to release, crossings, detached fur or a changed plant. Confirm convergence and bound each reported error. Link evidence and publish the accepted interface, settings, tolerances and revision for the regional workers.

## Failed check

Supervisor at `7c3e3360`. At 48.25 pectoral element 53 reached fibre ratio 3.2922 although the volume-weighted muscle ratio was 1.6205. At 48 the subdivided element 452 reached 3.6908. Check the loaded sheet attachment and material distribution, rerun after correcting the local strain. Hold regional work.

## Integration checks held at 7c3e3360

1. Solver traced the local elongation at 48.25 to the final narrowing span of pectoral belly. Keep the unconditioned 08 model as a control. Use rest section area to grade axial resistance under the envelope. Repeat the stride and off-walk motions.
2. Anatomy found four rib crossings under graded pectorals at crouch 10.25. Doubling contact stiffness only after a failed key missed the true midpoint at 9.875. Check the sweep through actual intermediate poses and retain the accepted penalty on release.
3. Supervisor rejected the first whole shoulder despite 89.75% axilla retention at 37. The interior cutaway had 161 sharp edges above 30 degrees on the flank, and the original inner surface crossed the render transition. Bound clearance gradients and reconstruct physical thickness on the joined triangulation. Keep the sliding point correspondence separately.
4. Evidence measured 32.10 degrees of turn over 0.08 BU at the forearm at 37 and a sharp rib boundary behind the arm. Spreading only the wrist residual preserved the core. Increasing tangential traction elsewhere produced crossings at 38. Pure bending in the transition instead collapsed triangle 38089,38072,38071 to 5% area at 37. Include both shear and area resistance alongside the bending energy and recheck all motion.

## Verification

### Reproduction and limits

Use the accepted 005.12 revision of `src/Pepper.blend`. The conditioning module builds 924 tetrahedra on 456 nodes, with material grading on pectorals and latissimus based on reference cross section. Preserve the 12 kPa series compliance. The effective strain of these grouped sheets is a model estimate. Peak whole pectoral path ratio 1.635 at 48. Peak element 2.069 at 48, with up to 0.504% of muscle volume above 2 in the walk. [Fibre and tendon results](12-fibres-accepted.csv) distinguish these measurements.

Start the approach at 26 and hold for twelve steps after the eight-step ramp. The [four passes](12-path.csv) include three settling cycles before the filmed stride. The 96 Hz initial state is stored at 58.75 of the preceding cycle. [Contact and volume at eighth frames](12-audit.csv) across the four passes show worst 4.701% local volume change at 40.875, 0.07335% whole at 33.375 and 0.00044827 BU interpolated drift at 46.875. Maximum force residual 9.966 × 10⁻⁶ N at 53.5. No physical crossing or depth. The [periodic comparison](12-settling.csv) measures remaining position and velocity drift.

At 40, [swapping the driven triceps](12-contrast.csv) under the full envelope moved the receiver by 0.001834 and 0.004591 BU. With direct contact off, transmission through the other tissues remained 0.0000358 and 0.0001312 BU. Both responses [repeat](12-fixed.csv) after subdivision and exceed the disabled response by at least 25 times. [Direction comparison](12-transfer.csv) supports reciprocal motion, with sensitivity to spatial discretization. The disabled test lets the heads intersect. Subtracting its skin response does not isolate a reliable local pressure vector.

[Convergence](12-resolution.csv) compares 96 Hz to 192 Hz, a 0.04 BU pressure grid to 0.02 and 17 controlled one-step probes on 7,392 tetrahedra. [Sixteenth-frame samples](12-midpoints-rate.csv) include actual intermediate rig transforms. Halving the time step moves open skin by at most 0.00299 BU. Subdivision moves it by 0.0300 BU with reselected extension samples and 0.009994 BU with material landmarks held fixed. Keep those IDs stable. [Area comparison](12-area.csv) shows the conclusion at 34 and 37 survives both changes. The pressure quadrature grid cuts the latissimus near 48. This internal integration error disappears with extra edge samples. The [quadrature check](12-quadrature.csv) found less than 1% net force change. Check physical clearance on the reconstructed surfaces.

Use the embedded `stride.specification()`, `job.outputs(spec)` and `bake.read_inputs(spec)` for the dated samples, activation, geometry, masks and motion. The `carrier` array tracks deep support. The sliding material points are in `skin` with `face` and `bary`. The final joined surface drives the outer column integration. `outer` and `inner` are on that triangulation. Bending, area and shear resistance share the seam, with local diffusion of the wrist residual. Pose tests use the [same editable controls](12-poses.py). Check the true midpoint in `separate.Advance`. On failed contact hold any higher stiffness through the rest of that trajectory.

Use [measured bounds](12-bounds.csv) for the next regions. Require positive elements, positive column Jacobians, no physical intersection or penetration, 10⁻⁵ N force residual, 7% local and 0.1% whole muscle volume error, 6% maximum tendon extension and 2.2 maximum active fibre ratio. Require attachments within 10⁻⁶ BU on keys and 0.0005 BU on playback. Check the [settled open patch](12-seam.csv) within 0.0005 BU on muscle and 0.00025 BU on skin. [Surface motion](12-motion.csv) includes step sizes. Keep the 0.45 to 2.2 principal range on the sliding sheet and inspect any connected transfer region outside that interval for new pinching.

### Beyond the walk

The [1080p study](005-12-range-1080p.mp4) first plays at 24 fps and then shows every 96 Hz sample at quarter speed. The marked vertices remain the same through isolated elbow and blade motion, a 0.36 BU crouch and a 0.73 BU reach. [1,028 observations](12-range.csv), [finer intervals](12-range-refined.csv) and [pads](12-pads-range.csv) cleared all physical contacts and preserved the cheek and planted feet. Peak local and whole errors were 4.040% and 0.0413%, tendon extension 3.201%, interpolated anchor drift 0.000294 BU and physical fat drift 0.01305%. Reach slip reached 6.42 mm. A shallow collar fold closes during the crouch and opens on return, with residual seam motion up to 0.794 mm. The integrated contact check doubled the penalty to 3,600 N/m from pose 10 onward in the crouch.

The authored out-of-range neutral bypass remains unchanged. In a separate [first simulated neutral](12-neutral-reference.png) with identity transforms and zero activation, [chest and upper arm spans](12-sections.csv) differed by about 1.1% from the original evaluated character. [Reference measurements](12-rig.csv) include the missing forearm fill below the elbow. The isolated shoulder omits those muscles. Recheck the forearm in 13, especially around 0.77 and 0.82 BU height where the posterior edge moved up to 8.58 mm.

### Saved walk and edits

At 24 fps the live build took 402.64 s, including 336.72 s for the solve. Process peak 6,686,964 KiB includes Blender, scene and prior work. 12,170,785 bytes of rebuild inputs, 81,164,369 of layer data and 9,518,652 of playback, about 206 MiB for the file with the walk bank. The Text Editor commands are `Tissue Rebuild` and `Tissue Restore`. Playback runs with script execution disabled.

A 1 mm edit of Front.L local X at frame 35 invalidated playback even at 54.25. Rebuilt 33.5 through 36.5 from the state at 33.25 in 60.17 s. After saving and reopening, the 13 samples matched their new inputs. Peak core displacement at 35 was 0.005897 BU, with 3.0643% peak element volume error and zero penetration over the edit. Restored the original key, action hash and prior bank, saved again and checked the reopened input digest `7dcbcaf15c22f079e1d51fd0f4ac8612828429c8a8fd43411b75547238352e7c`. Both a pose edit and an activation edit invalidate that bank. The extra edit bank accounts for the increase to 217 MiB.

[Actual playback](12-playback.csv) sampled 257 times at 192 Hz. Zero intersections in the tested layers. Minimum physical thickness 0.001810 BU and minimum column Jacobian 4.826 × 10⁻⁷ at 38. Worst interpolated fat volume error 0.04355% at 36.125. Limit this to 0.05% joined, 0.025% open. In the transition to existing controls, worst principal values relative to rest were 0.3967 at 42 and 2.3297 at 31. Area stayed above 0.422 at 48. Require 0.38 to 2.4 and area above 0.4 there, including the interpolated samples. The integrated surface requires more allowance at its constrained edge than the free sheet.

Scrubbing backwards reproduced all checked positions exactly. Travel translation differed by at most 0.00000483 BU at 59. [Pads](12-pads.csv) and all four groom bindings passed. [499 roots on the marked patch](12-root.csv) stayed within 0.000000071 BU. Holding the legacy boundary at 27 gives 0.0001235 BU joined seam error. With animated boundaries, vertex 26326 moves 0.03856 BU between 27 and 59 even on the original. Its tissue weight is zero. Head motion differs between strides. The one-sided velocity difference reaches 0.698 BU/s at vertex 38360. Use the complete 96-frame cycle in 17 and compare the two sides of the wrap with the original linear keys. Require no new velocity jump, allowing the measured settling error.

### Visual review

[Areas](12-patch.csv), [principal stretches](12-strain.csv) and [per-triangle data](12-strain.npz) use the original IDs. Reference area 0.062250 BU² versus 0.063839. At 34 the area rose from 0.03852 to 0.05663 BU², or 60.34% to 90.97% of each reference. At 37 it rose from 0.03462 to 0.05612 BU², or 54.24% to 90.16%. Minimum retention 85.06% at 40.125. Recovery is partly transverse stretch. At 37 the medians are 1.497 and 0.586, with a [28.67 degree change](12-direction-37.png) in the compression direction. See [directions](12-directions.csv) and [frame 40](12-direction-40.png). The [tracked centroid](12-track.csv) travels 37.67 mm in blade coordinates at 40.75 and 18.94 mm relative to the moving long head at 48.

At 43 the flank median minor stretch drops from 0.777 to 0.586. The area below 0.6 expands from 27.63% to 55.19%, but the area below 0.5 falls from 10.59% to 1.44%. The [local distributions](12-local-stretch.csv) show less severe compression at the worst pose in all three regions. The [fold](12-ridge.csv) has 31 edges above 30 degrees at 40, five at 42 and none at 43. The dark occlusion behind the arm opens cleanly. The front and opposite side show broad compression without a transferred notch. Two shallow lines near the sternum at 53 soften by 57. Recheck that area in 16 and 17.

Watch the [matched before and after](005-12-comparison-1080p.mp4) at normal and quarter speed. Follow the [cutaway and marked patch](005-12-layers-1080p.mp4) and compare [stretch in both directions](12-strain.png). The slow walk review holds each filmed pose for four frames. The numerical playback tests also cover the intervening poses. This passes the second checkpoint for the left shoulder only. Use this revision unchanged as the common input to 13, 14 and 16.
