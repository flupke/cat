# 002 Simulate skin over bone-driven muscles

In [src/Pepper.blend](../../../src/Pepper.blend), the foreleg narrows below the elbow and bends in a continuous S during swing. The wrist loses definition. See the [reported pose](002-foreleg.png). Its exact frame is unknown.

## Scope

- Inspect the existing 18 muscle meshes, joint-driven contractions and corrective shapes. Check joint placement, weights and smoothing before adding simulation. Preserve Volume was already enabled when the issue was reported.
- Prototype one foreleg first. Model muscle attachments to the bones, preserve muscle volume through flexion and simulate the skin sliding and compressing over those volumes.
- Compare with the baseline before extending the approach to the other limbs. Preserve the editable rig and the groom binding. Verify any simulation cache can be regenerated after reopening.

## Acceptance

- Inspect side and front views through stance, lift, peak flexion and landing. Start with frames 8, 10 and 12 on the left and 24, 26 and 28 on the right, then check the next two strides.
- Compare cross-sectional areas at consistent positions along the bone axes before and after the change. Review the moving silhouette for local collapse, stretching and rubbery bends. The elbow and wrist should read as distinct joints.
- Check all 96 frames for skin crossings, muscle breakthrough, detached fur or pads, and sliding paws. Preserve the hind paws landing in the front prints.
- With travel off, compare frames 1 and 97 after simulation has settled. Verify the loop plays cleanly across the seam. Record the comparison in this ticket and link the finished videos beside it.

## Verification

Reopened in Blender 5.2.3 with automatic scripts disabled. The left foreleg prototype reduced torso influence and wrist smoothing before applying the approach to both sides. All 18 muscles now follow bone attachments and vary in volume by less than 0.002% through Stroll. The skin solves contact and tangential slip independently on each pose. No cache or warm-up is required.

Reviewed side and front renders through three strides. The forearm stays fuller between distinct elbow and wrist bends. At 55%, 65%, 75% and 85% along the forearm axis, minimum cross-sectional areas over both sides and 96 frames rose from 0.0457, 0.0403, 0.0374 and 0.0370 to 0.0517, 0.0482, 0.0437 and 0.0400 square Blender units against `72893b45`.

No limb intersections or muscle breakthrough in 96 frames. All four grooms and 22 pads stayed attached. Travel-on paw paths matched the baseline, including stationary plants and the 0.012-unit offset within the front prints. With Travel off, frames 1 and 97 matched exactly in skin, muscles, groom, pads and front and side render pixels. The seam played cleanly.

Todo follow-up. A single face mesh intersection at frame 20 also occurs in the baseline.

## Proofs

- [Foreleg comparison before and after the change](foreleg-comparison.png)
- [Skeleton and muscles under translucent skin](Pepper-anatomy-1080p.mp4) (1080p, 10 seconds)
- [Final reel with the updated character](Pepper-reel-HQ-1080p.mp4) (1080p, 15 seconds, with sound)
