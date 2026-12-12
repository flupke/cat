# 005.01 Capture the untouched character

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Start from the untouched character

Deliver a repeatable read-only baseline check and matched reference shots before the first character edit. Use [the existing measurements](ticket.md#what-breaks-today) and [004’s verified walk](../../done/004/ticket.md#verification).

1. Identify the saved revision, Blender version, frame rate, unit scale, rig and Travel transform. Distinguish an assumed physical size from a measured scene distance. Publish the bone and surface IDs and coordinate conversion for the other workers.
2. Record rest topology and groom bindings. Sum the evaluated areas of all 200 [axilla triangles](left-axilla.csv) at 27, 34, 37 and 43. Freeze neighbouring chest and flank patches, a thigh patch and control samples on the face, paws and tail. Save their indices and the two principal stretch measurements.
3. Capture neutral and Stroll 27 through 59 from both sides and front, bare and groomed. Record camera settings and a reusable lighting setup. Collect 96 frames of pad contacts with Travel on and the loop seam with Travel off. Preserve data needed to render final matched comparisons.

## Acceptance

Reproduce the published area ratios to their displayed precision and the contact order from 004. Explain any revision or topology mismatch before accepting the baseline. Supply rerunnable checks, comparison frames and the fixed patch definitions. Keep the saved original available through its local jj revision.

## Verification

Reopened local jj revision `37673661` in Blender 5.2.3 LTS with automatic scripts disabled. The [matched views](005-01-baseline-1080p.mp4) cover neutral and frames 27 through 59, bare and groomed, from both sides and the front. The original notch is clearest behind the left arm during lift.

Use `Pepper Rig` rest space, +X left, −Y forward and +Z up. Bone names and zero-based `Pepper | Skin` IDs are stable. Both object transforms are identity. The [manifest](01-bindings.json) records 74,861 vertices, 149,718 triangles, four groom binding hashes and all patch sizes. Blender unit scale stays at 1. The measured blade head height is 2.16 BU. Assuming 0.27 m there gives 0.125 m/BU for tissue. Use seconds `(frame + subframe - 1) / 24` and solve with Travel off. See the [sampling example](01-sampling.py). Apply the difference of Root translations once for world playback.

All 200 [axilla triangles](left-axilla.csv) match the rest triangulation. At 27, 34, 37 and 43 their summed areas are 0.06383926, 0.03852141, 0.03462437 and 0.05145123 BU². Retention is 100%, 60.3413%, 54.2368% and 80.5950%. At 37 the median principal stretches are 0.9822 and 0.5402. The whole-frame minimum is 53.504% at 38. Sampling 37 through 39 every 1/16 frame gives 53.483% at 37.75. Chest, flank and thigh reach 75.09%, 60.37% and 68.39% at 40, 38 and 38. See the [fixed selections](01-patches.npz), [summary](01-strain.csv) [per-triangle measurements](01-strain.npz) and [stretch plot](01-strain.png) from [01-plot.py](01-plot.py).

The [96-frame pad samples](01-pads.csv) reproduce 004. Right hind, right front, left hind and left front land at 27, 33, 43 and 49 modulo 32. Two and three paws each support 48 frames. Peak support floor error is 9.23 × 10⁻⁸ BU and sampled print displacement stays below 0.00184 BU. Travel off gives byte-identical skin, pads, claws and groom positions at 1 and 97. The linear keys already have unequal incoming and outgoing slopes. Second-order one-sided skin velocities at 1/64 frame spacing differ by 0.49087 BU/s RMS, peaking at 1.8911 BU/s on left hind paw vertex 70731.

Run the [check](01-check.py), [Cycles cameras and lights](01-shots.py) and [video assembly](01-video.py) from the project root. Supply the original from jj as `$original` and this folder as `$ticket`. Add `--candidate` after the output directory to measure a revised file.

```sh
blender -b -Y "$original" --python-exit-code 1 -P "$ticket/01-check.py" -- "$ticket" renders/005/check
blender -b -Y "$original" --python-exit-code 1 -P "$ticket/01-shots.py" -- renders/005/check/matched
python3 "$ticket/01-video.py" renders/005/check
```
