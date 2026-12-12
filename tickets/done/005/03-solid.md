# 005.03 Solve one active muscle and tendon

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Start from the untouched character

Deliver one reusable volume solver for closed, irregular muscles. Use the [active fibre reference](ticket.md#prove-the-method-on-one-shoulder) and keep the material model and its assumptions inspectable.

1. Define the element layout, fibre field, stiff noncontractile tendon zones and distributed anchors. Provide a small asymmetric mesh and a broad sheet for tests. Document rest volume, scale and parameter units.
2. Implement passive resistance, activation independent of pose and local volume preservation. Expose a way for 04 to apply contact during the solve and for 05 to supply fitted rest geometry.
3. Compare rest, passive stretch, shortening under load and increasing tension at fixed endpoints. Repeat at a smaller step and finer resolution. Track signed element volumes, tendon extension, anchor drift, response force, runtime and memory.

## Acceptance

Show a passive return towards rest, lateral expansion during shortening and a change in reaction at fixed length. Tendon regions must remain passive. Report worst local and global errors separately, including any inversions. Reject inversion, unstable refinement or volume preserved solely by rescaling the entire muscle.

## Verification

Reopened [Pepper.blend](../../../src/Pepper.blend) with automatic scripts off and repeated [352 samples](solid-check.csv). In the Blender console run `bpy.data.texts["Tissue / library.py"].as_module().load("check_solid").run()`. The embedded `solid` and `fixture` modules use NumPy. `Solid` takes rest BU positions, positive tetrahedra, rest fibre vectors, tendon flags and ordered footprint indices. `solve` accepts per-body targets, drive, seconds and an optional energy callback accumulating gradients in J/BU.

The [active fibre reference](https://graphics.stanford.edu/papers/fvm_sig03/) informed a simplified neo-Hookean material with tensile fibres and local volume penalty. Assumed shear, bulk, passive and active coefficients are 4.5, 240, 12 and 9 kPa. Tendons have four times the shear modulus, 180 kPa passive fibres and zero drive. The solver is quasistatic by default. These trials use 3,000 N·s/m⁴ drag and no collisions or gravity.

At 0.125 m/BU the irregular belly and broad sheet occupy 6.295 and 7.590 cm³. At 48 Hz and 1,536 tetrahedra, 0.2 N stretched the belly to 105.22% and unloading returned it to 100.003%. Half activation under load shortened it to 89.33% while width rose to 109.66%. At fixed length the belly and sheet reactions rose from zero to 0.507 and 0.596 N.

The worst local loss was 4.6454% on sheet element 39 at test frame 17, 192 elements and 48 Hz. Whole loss peaked there at 0.34486%. Mean absolute local and whole errors were 0.2424% and 0.0730%. Tendon stretch peaked at 3.8184% on the belly at 13. No inversions or anchor drift. Halving the step from 1/24 s changed length ratio by at most 0.000028. Eight-way refinement changed it by up to 0.01087. Reopened solve time was 13.99 s, peak Blender RSS 1,072,264 KiB and peak free residual 9.98 × 10⁻⁶ N or less. Independent rigid rotation tests preserved local volume within 5 × 10⁻¹⁴.
