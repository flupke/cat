# 001 Make the character file self-explanatory

Open [src/Pepper.blend](../../../src/Pepper.blend). An artist or agent should be able to find, pose and inspect Pepper without conversation history or a separate manual.

## Scope

- Group controls, skeleton, muscle meshes, skin, groom, animation and studio objects by purpose. Choose names that make their relationships clear in the Outliner and rig UI.
- Make the active walk, facial controls, travel and muscle controls easy to find. Keep technical components inspectable.
- Review unused data and older actions. Check dependencies before removing anything. Preserve intentional alternatives and repair any references affected by renames.

## Acceptance

- In a fresh session, locate the main controls, play the walk, pose the mouth, inspect the muscle layer and trace a foreleg from its controller to the coat using only the file.
- Compare matching poses and renders against the starting revision. Preserve appearance, existing deformation, fur bindings, animation timing and the loop seam.
- Reopen with automatic scripts disabled. Verify that drivers and dependencies resolve. Keep the separate reel unchanged.

## Verification

Reopened in Blender 5.2.3 with automatic scripts disabled. Played Stroll across the seam, posed the jaw, revealed all 18 muscles and tested Front.L, Travel and Muscle tone. All 43 drivers and 878 animation curves resolved. The four alternate walks and Meow remain available.

Against `d41c60ae`, bone transforms, skin vertices and muscle values matched on frames 1 through 97. Frames 1 and 97 matched exactly. All four groom bindings and seven sampled fur poses matched. EEVEE previews at frames 1, 10, 26, 96 and 97 were pixel-identical. The reel checksum was unchanged.

## Proofs

- [Rig guide and Stroll timeline](rig-guide.png)
- [Pose controls and bone collections](pose-controls.png)
