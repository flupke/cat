# 005.07 Build editable playback and invalidation

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [01](01-baseline.md)

Deliver an in-file bake and rebuild workflow using a small test mesh first. Let the supervisor repeat the test with the actual shoulder in 12.

1. Record solver version, material and attachment settings, geometry, sample times, activation and the evaluated motion used for each bake. Keep playback deterministic when scrubbing backwards or jumping to a frame.
2. Detect changes to those inputs. Prevent a stale bake from silently driving the edited pose. Provide an explicit in-Blender rebuild operation, progress or failure feedback and a way to restore the previous valid result.
3. Exercise an edited joint pose, changed material and unchanged input separately. Test the saved result after reopening with automatic script execution disabled. Document how to start a rebuild and what the user sees when the solver is inactive.

## Acceptance

Demonstrate stale detection, a changed rebuild and repeatable untouched playback. A failed rebuild must preserve the previous valid data and identify its input version. Record size, solve time and memory. Reject external runtime dependencies or a workflow that requires editing the source for every pose.

## Verification

At the 005.07 checkpoint open `Tissue Rebuild` in the Text Editor and press Alt-P. The test strip is hidden by default. Reveal `Tissue | Playback sample` and scrub 27 through 59. On `Tissue | Strip`, Playback 0 forces bypass and Valid 0 returns the original geometry. Change Pressure or key a joint and rebuild. Status names failures. Run `Tissue Restore` to swap completed results without changing the animation. Later integrations replace this fixture with the character.

The embedded `bake.rebuild(spec)` takes ordered render IDs, ownership weights, frame times, a bone list, numeric settings, immutable arrays, version and solver. The solver receives frames, Travel-off matrices, settings and inputs and returns F × N × 3 BU coordinates. Native drivers compare evaluated poses with an independent reference, upstream key coordinates, settings, playback range and FPS. The explicit rebuild additionally hashes geometry, sources, inputs, action handles and sampled motion. Manual source and geometry edits require running the rebuild check. Geometry Nodes adds Root translation once.

Reopened with automatic scripts off and ran the [strip test](verify_bake.py) in memory. The [test output](07-reopen.txt) records ten out-of-order samples per Travel setting including fractional frames. Worst errors were 1.77 × 10⁻⁷ BU off and 2.60 × 10⁻⁷ BU on. Translation, rotation, Pressure and an earlier key edit all disabled stale playback. Editing Front.L at 35 also triggered bypass at 54.25. Rebuilding moved the strip by 0.012766 BU. Doubling Pressure moved it by 0.040000 BU. Unchanged input retained its digest. An intentional nonfinite result kept the valid bake and restoring the previous one reproduced the prior coordinates exactly.

For 18 vertices and 33 frames, 7,128 sample bytes, 216 mapping bytes and 12,039 encoded input bytes exclude Blender object and action overhead. The live build took 5.11 s including capture, with 0.000075 s in the example solver. Peak live process RSS was 6,686,964 KiB including the open character.
