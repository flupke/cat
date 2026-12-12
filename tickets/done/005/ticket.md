# 005 Simulate Pepper’s muscles and skin over an articulated skeleton

When Pepper pulls a foreleg back, the shoulder blade should travel under the coat, the chest should keep its fullness and a soft fold should form behind the arm and open again on reach. When the hind leg folds, the thigh should move against the flank without carving a hollow under the rump or stamping individual muscles into the coat.

Keep the poses editable in [Pepper.blend](../../../src/Pepper.blend). Use Stroll to prescribe joint motion. Let the physical interaction of the layers determine the body surface from the base of the neck through the trunk and limbs. Preserve Pepper’s neutral proportions, face, paw contacts, tail animation and coat. Start on the left shoulder and adjoining chest, then extend the validated system to both sides and the hindquarters.

## Supervisor plan

005 is one queue item. Its 19 subtickets stay beside this file, including after the move to done. Use `005.06` to refer to row 06. Only the supervisor edits this table, integrates changes in Blender and commits with local jj. Read [the project rules](../../../AGENTS.md) before dispatch.

### Dispatch board

Start with **01, 02 and 03 in parallel** on the same saved revision. Keep Pepper unchanged until 01 passes. A row is ready when it is open and every ID in **Needs** has passed. Use up to three workers alongside the supervisor. Give 04 and 05 priority over 07 if slots are scarce.

| ID | Assignment | Lead | Needs | State | Owner and revision |
| --- | --- | --- | --- | --- | --- |
| 01 | [Capture the untouched character](01-baseline.md) | Evidence | none | passed | Evidence @ tpksnukzsu |
| 02 | [Fit the left shoulder skeleton](02-bones.md) | Anatomy | none | passed | Anatomy @ ttrsukprxz |
| 03 | [Solve one active muscle and tendon](03-solid.md) | Solver | none | passed | Solver @ lwwmxssxpq |
| 04 | [Resolve contact and self-contact](04-contact.md) | Solver | 01 | passed | Solver @ skmoupvlmk |
| 05 | [Fit two contacting shoulder muscles](05-pair.md) | Anatomy | 02 | passed | Anatomy @ mosprmltrq |
| 05b | [Check tendon convergence](05b-tendon.md) | Solver | 03, 04 | passed | Anatomy @ rmuwsuwywk |
| 06 | [Prove two-way pressure on Pepper](06-pressure.md) | Supervisor | 03, 04, 05, 05b | passed | Supervisor @ purxzpvvkt |
| 07 | [Build editable playback and invalidation](07-bake.md) | Tools | 01 | passed | Tools @ ltylywsskn |
| 07b | [Store large rebuild inputs](07b-storage.md) | Supervisor | 07 | passed | Supervisor @ tslnqmyqwq |
| 07c | [Cycle settled playback through later cuts](07c-loop.md) | Supervisor | 12 | passed | Supervisor @ ukpxspyoko |
| 08 | [Complete the left shoulder muscles](08-shoulder.md) | Anatomy | 06 | passed | Anatomy @ knkzxtnvlo |
| 09 | [Couple fascia and fat to muscle](09-fascia.md) | Solver | 06 | passed | Solver @ zwpzykmppo |
| 09b | [Stabilize loading of the thin sheets](09b-sheets.md) | Solver | 09 | passed | Solver @ kuwrxuwzlt |
| 10 | [Solve sliding skin and folds](10-skin.md) | Surface | 06 | passed | Surface @ xxomvynlnp |
| 10b | [Check skin across all shoulder groups](10b-contact.md) | Surface | 08, 09, 10 | passed | Anatomy @ ktqoxnsqyw |
| 11 | [Bind the render mesh and groom](11-coat.md) | Rig | 07, 07b, 10 | passed | Rig @ lxrmtlwyxx |
| 12 | [Accept one complete shoulder](12-stride.md) | Supervisor | 08, 09, 09b, 10b, 11 | passed | Supervisor @ kztpvmrlux |
| 13 | [Complete both forelimbs](13-forelegs.md) | Anatomy | 12 | passed | Solver @ vvqumytrlr |
| 14 | [Fit the pelvis and hind joints](14-pelvis.md) | Anatomy | 12 | passed | Anatomy @ lsumrtqktz |
| 15 | [Build the thigh and lower leg layers](15-hindlegs.md) | Anatomy | 14 | passed | Anatomy @ onoysnznpp |
| 16 | [Connect the neck, chest and flank](16-trunk.md) | Anatomy | 12 | passed | Evidence @ tqyxqksmqr |
| 17 | [Integrate the full character](17-body.md) | Supervisor | 07c, 13, 15, 16 | passed | Supervisor @ xytpovvmxy |
| 18 | [Verify motion and contacts independently](18-regression.md) | Review | 17 | passed | Review @ xtspyvxury |
| 19 | [Update the reel and close 005](19-reel.md) | Supervisor | 18 | passed | Supervisor @ okskkrkuzu |

### Run one assignment

1. **Claim.** Check the saved file, unsaved live changes and `jj status`. Enter `active`, owner and base commit. Give each batch a read-only copy of its accepted input under `renders/005/` so later live saves cannot change a running test. Send the worker the brief below. On resume, reconcile active rows with owners and saved revisions before reassigning.
2. **Prepare in parallel.** Workers own disjoint drafts under `renders/005/NN/`, including Python modules, input arrays, tests or renders. They may inspect saved files in background Blender and test numerical code in memory. Keep drafts reproducible until integration. No worker edits a live scene, writes a blend file, commits or changes shared tickets. A supervisor row can use a separate read-only reviewer.
3. **Integrate serially.** Mark `review` on delivery. Check the base revision against current inputs and rerun affected tests on drift. For character changes, preserve unsaved work before switching files and use the main window through Blender MCP. Import the named module or geometry into [Pepper.blend](../../../src/Pepper.blend), inspect and save. Keep final sources, controls and rebuild inputs inside Blender. Background Blender can verify saved results and render. Follow the project rule if live editing is blocked.
4. **Accept.** Reopen the save for verification. Check the row's tests, review its evidence and append actual results, worst frames, limitations and relative proof links to that subticket. Mark `passed` and checkpoint locally with the ID in the commit subject. Record the accepted revision on the board for the next dispatch. Only move the entire 005 folder after 19 and [parent acceptance](#acceptance).
5. **On failure**, mark `blocked` with the failing pose, measured error and owner in the subticket. Return the smallest reproducer to the responsible row. Reopen affected descendants, invalidate dependent bakes and rerun their checks before reuse. Unaffected work can continue. If an assignment needs splitting, add rows here and redirect dependencies within 005.

**Worker brief** (fill in the brackets)

> Take 005.[ID] at [commit] using [saved input and accepted upstream results]. Read the linked row, shared contract and cited references. Own only renders/005/[ID]/. Return the draft paths, Blender integration steps, test command, measurements, failing cases and assumptions. Flag any shared interface change before relying on it. Leave live integration and jj to the supervisor.

### Shared contract

- **Coordinates.** Use stable IDs and rest topology. Hand off positions in armature rest space, transforms from each bone's rest frame to its posed frame in armature space, and an explicit world transform for Travel. Apply Travel once. Record metres per Blender unit, time in seconds, frame rate, reference pose and sample times in 01. Use bone-local attachment footprints.
- **Inputs.** Separate immutable geometry, material and attachment data from sampled poses and activation. Share indexed rest vertices, volume elements, oriented boundary triangles, fibre directions, tendon regions and contact exclusions by ID.
- **Interface owners.** 01 publishes scale and sample conventions, 02 rigid transforms and landmarks, 03 volume elements and contact callbacks, 07 the bake format, 09 the support surface and 10 the skin output. Have each publish a minimal example in its draft directory as soon as a peer needs it. Record accepted conventions in the owning subticket. Recheck early fixtures against 01 before using them on Pepper.
- **Outputs.** Return positions and velocities by stable ID, contact pairs and depths, signed local and total volume changes, attachment error and solver cost. Keep render vertex IDs and groom root mapping stable. Include frame, subframe, units, mesh resolution and settings with measurements. A worker can test against a small fixture while a peer builds the real input. The supervisor must repeat joint tests using the real outputs at the next integration row.
- **Evidence.** Use the same cameras, poses, solver settings and named patches for comparisons, varying only the factor under test. Report the worst case as well as averages. Test the actual interpolated playback between keys, refine sampling near extrema and disclose the sample spacing. Keep final proofs here by filename and intermediate renders under `renders/`. No runtime dependency on drafts.

### Integration order

1. **06 decides whether to proceed with layering.** Combine 02 and 05 with 03 and 04. Require reciprocal displacement above numerical noise with stationary bones and stable contact during motion. If it fails, isolate attachments, the material model and contact in that order. Keep 08 through 12 waiting.
2. **12 decides whether to expand beyond one shoulder.** Combine 08, 09, 10 and 11 through 07. Freeze measured tolerances, approved geometry and the playback interface after passing the stride. Keep 13 through 16 waiting if the crease remains or strain moves elsewhere.
3. **17 combines regions.** Share one accepted shoulder revision with 13, 14 and 16. Give 15 the accepted pelvis from 14. Resolve seams and shared contacts once in 17. Send a fixed candidate to 18 for independent checks. Any character edit after 18 requires rechecking the affected results before refreshing the reel in 19.

## What breaks today

Compare the supplied [extended pose](extended.png), [flexed foreleg and thigh](flexed.png) and [marked hind leg](hind-leg.png). In Stroll, inspect frames 27, 34, 37 and 43 from Pepper’s left. Watch the dark notch behind the arm and the abrupt change in contour from the rump into the raised leg.

![The same orange skin patch at three stages of deformation, without fur](stroll-skin.png)

On the saved character at `32798ab14214`, I tracked [200 triangles behind the left foreleg](left-axilla.csv). Each row lists three zero-based vertex indices on `Pepper | Skin`. Sum their 3D areas on the evaluated mesh in Blender units squared. Keep this selection fixed, including triangles hidden in the fold.

| Stroll frame | 27 | 34 | 37 | 43 |
| --- | ---: | ---: | ---: | ---: |
| Surface area | 0.06384 | 0.03852 | 0.03462 | 0.05145 |
| Relative to 27 | 100% | 60.3% | 54.2% | 80.6% |

At 37, disabling the 18 muscle shape keys and all modifiers after the armature leaves 55.0% of that version’s frame 27 area. With everything enabled, the median triangle retains 98% of its length along its least compressed direction and 54% along the other. The skin is being squeezed mostly in one direction. The final contact pass does little to relieve it and makes individual bulges more visible behind the hip.

There is also an attachment error. Both triceps meshes run from `Shoulder` to `Arm`. Their contraction drivers measure `Arm` to `Wrist`. The shape can change as the elbow bends even though the muscle ends above the joint. The long head should run from the scapula to the olecranon on the ulna, crossing the elbow.

## Build from the inside out

1. **Rigid bones.** Fit solid collision geometry for the rib cage, spine segments, pelvis, shoulder blades and limb bones to Pepper. Check physical scale before assigning gravity, density or stiffness. Drive each rigid piece from the rig without stretch or shear. Keep joint surfaces aligned. Allow the blade to rotate and glide over the ribs in its muscular sling. Check the [cat shoulder X-ray study](https://pubmed.ncbi.nlm.nih.gov/8714697/) against [003’s Stroll landmarks](../../done/003/ticket.md#verification).

2. **Muscles and tendons.** Build closed volumes with fibre directions, passive resistance to stretch and active tension. Conserve volume locally as fibres shorten and the belly expands sideways. Give tendons stiff, noncontractile regions and spread attachments over their actual footprints. Preserve broad sheets where the anatomy calls for them. Let muscles slide, press against neighbours and wrap around bones. A correct total volume can hide local collapse.

3. **Fascia and fat.** Enclose muscle groups in a continuous connective layer that transmits tension across gaps. Include soft tissue of varying thickness, especially behind the foreleg and over the flank. Solve contact in both directions so the envelope can restrain a bulge and the displaced tissue can move elsewhere. Check how the envelope bridges the space between the upper arm and chest during flexion.

4. **Skin and fur.** Give the skin a rest shape, resistance to stretch, shear and bending, and self-contact. Hold it close to the soft tissue while permitting tangential movement. Vary tethering by region. Preserve enough slack to fold and unfold. Transfer that motion to the existing render mesh with stable vertex identities and groom roots. In solved regions, remove the old direct bone deformation and muscle bulges from the final surface path. Blend into existing face, paw and tail controls at the boundaries.

## Fit the anatomy

Use Reighard and Jennings, [*Anatomy of the Cat*](https://www.gutenberg.org/cache/epub/58394/pg58394-images.html), for the plates below. Use the attachment areas and overlap order. Fit dimensions to Pepper.

| Region | What to trace |
| --- | --- |
| Rib cage to shoulder | [Deep trunk, fig. 73](rib-cage-73.jpg) and [inner blade, fig. 78](scapula-inner-78.jpg). Follow serratus from ribs to blade. Leave room for it between the two solids. |
| Shoulder to elbow | [Outer blade, fig. 76](scapula-outer-76.jpg), [inner upper arm, fig. 77](arm-inner-77.jpg) and [ulna, fig. 86](ulna-86.jpg). Fit the broad infraspinatus origin, deltoids and separate triceps heads. Trace **i** on fig. 78 to **b** on fig. 86 for the long head. |
| Armpit | Follow the [latissimus over the ribs](../../done/003/muscles-68.jpg), its relation to teres major and the pectorals in fig. 77, and the [fat in the axilla described under xiphihumeralis](https://www.gutenberg.org/cache/epub/58394/pg58394-images.html#Fig65). |
| Pelvis to hock | Compare the [outer leg](../../done/003/hindlimb-90.jpg) and [deep medial thigh, fig. 92](thigh-inner-92.jpg). Give the gluteals, quadriceps and broad biceps femoris space to move against the flank. Check paths against the [3D feline hindlimb model](https://pmc.ncbi.nlm.nih.gov/articles/PMC2043500/). |

Use [Rahmati et al., forelimb geometry and walking activity](https://doi.org/10.1113/JP287448) to estimate when each group carries load. Keep activation separate from length. A muscle can bear load without shortening. Record inferred activation curves and material parameters as modelling choices. The prescribed walk alone cannot identify [a unique activation pattern](https://pmc.ncbi.nlm.nih.gov/articles/PMC4021711/).

## Production references

For *Hulk* (2003), [ILM creature developer Aaron Ferguson](https://www.cgw.com/Publications/CGW/2003/Volume-26-Issue-7-July-2003-/CG-Superheroes-Body-Building.aspx) described 42 sculpted poses per shoulder. Joint motion blended those shapes. Springs added secondary motion and a relaxation pass let skin slide. [Animation supervisor Colin Brady](https://www.awn.com/vfxworld/ilm-taps-little-boy-lost-animating-cg-hulk) described artists correcting anatomy on individual keyframes.

The closer precedent is *Avengers: Age of Ultron* (2015). [ILM supervisor Ben Snow](https://www.awn.com/vfxworld/ilm-revs-avengers-action-hulk-v-hulkbuster) described animated muscles, a three-dimensional layer of flesh and a skin surface that slid over it on spring attachments. For Pepper, track a patch of skin as the shoulder blade passes beneath it. The coat should travel with that patch while the shoulder contour moves independently.

Disney’s [quadruped jaguar, figure 2](https://media.disneyanimation.com/uploads/production/publication_asset/134/asset/flesh_final_2016_04_22_10_00.pdf#page=2) shows why the intermediate layers matter. The team resolved contact between muscle groups, wrapped them in sliding fascia and simulated fat over that. [Wētā’s Tissue](https://www.wetafx.co.nz/research-and-tech/technology/tissue) and [SideFX’s coupled muscle and tissue workflow](https://www.sidefx.com/docs/houdini/muscles/overview) give further production examples.

## Blender proof of concept

Open [Tissue-PoC.blend](../../../src/Tissue-PoC.blend) in Blender 5.2.3. Choose a scene in the top bar and scrub the timeline. Numpad 0 restores the camera after orbiting. The file contains the Python sources and baked shape keys. Playback needs no add-on or automatic script execution. These are three separate experiments. Pepper and the reel retain their original rigs.

1. [Layer contact, 0:00](Tissue-PoC-1080p.mp4). At frame 1 the teal fan sits above two deeper volumes with different paths and attachment widths. At frame 149 the left control has 404 intersecting triangle pairs between muscles. Separating the layers in the middle control pushes the fan into itself, producing 73 self-intersecting pairs. The right version also constrains the opposing surfaces of the fold. The lines trace intersections at full bend. Counts are triangle pairs, not distinct holes.
2. [Elbow study, 0:10](Tissue-PoC-1080p.mp4#t=10). Hold the elbow at 70 degrees and compare frames 57 and 97. Contracting one flexor displaces the other. Across 75 test poses, the most compressed skin triangle retained 88.3% of its reference area with sliding and 58.6% pinned. This skin has free edges and slides along strips over an open connective sheet. The model conserves volume by cross-section. Individual wedge volumes varied by up to 1.43%.
3. [Shoulder test, 0:18](Tissue-PoC-1080p.mp4#t=18). Compare the same 200 triangles on a sample of Pepper’s Stroll surface with the perimeter fixed. The first spring test retained 89.3% at 37 but caused 1,190 crossing pairs on the sampled surface. Reject it. With elastic edge and area constraints, limited movement away from the support and a foldover check, retention rose from 60.3% to 71.4% at 34 and from 54.2% to 65.9% at 37. The surrounding patch retained 83.0% at 37 versus 82.3% originally. No self-crossings appeared in the 33 sampled poses. The crease remains visible. This test takes the original posed skin as support.

Reopened the file and checked the protected fold on all 240 playback frames. No surface crossings, complete containment or degenerate triangles were detected. Solving every frame brought worst whole-muscle volume drift below 0.0003% from 1.49% with four-frame interpolation. The embedded Text Editor scripts 03, 04 and 07 check the elbow, shoulder and layer experiments respectively.

### Moving blade, sliding skin and self-contact

The same file contains three more scenes. Each runs for 144 frames at 24 fps. Compare the left control with the right result. The first two share the same blade and muscle motion. The twist is an independent stress test.

1. [Blade glide, 0:00](Tissue-motion-1080p.mp4). Scrub to frame 106. The ivory blade rotates and travels diagonally beneath a broad fan with unequal attachments. With attachments alone, 186 to 280 triangle pairs crossed the blade per frame. Sampling the moving support beneath the fan and adjusting its thickness brought that count to zero. Worst local volume error across the 1,600 triangular columns was 1.60%. Whole-muscle drift stayed below 0.00001%.
2. [Surface glide, 0:06](Tissue-motion-1080p.mp4#t=6). Watch the purple skin patch around frame 99. Both sheets have identical moving boundaries over the same fascia. Letting interior points slide in two directions reduced the root mean square change in triangle area over the cycle from 16.5% to 9.6%. At the boundary it fell from 19.6% to 11.9%. The most compressed triangle retained 58.7% of its initial area versus 46.6% when tethered. Holding the bones still and changing only muscle drive moved the skin by up to 0.090 Blender units.
3. [Twist, 0:12](Tissue-motion-1080p.mp4#t=12). At frame 71 the striped muscle folds back on itself. The control peaked at 156 intersecting triangle pairs. Recomputing separation directions between nonadjacent elliptical sections in 3D kept both end centres fixed and prevented all detected crossings. Worst volume error was 0.22% per slice and 2.75% per wedge within a slice. Measuring total volume alone hides that difference.

Reopened the saved file with automatic scripts disabled. Ran Text Editor checks 12 and 17 on 145 poses including the repeated endpoint and on 144 halfway samples. The protected surfaces showed no crossings at those samples. This leaves possible contact between samples. The graphs show per-frame values, while the area figures above pool all poses.

**Remaining risk.** The blade pushes the fan from a known side. The skin is an open patch and the twist solver needs ordered sections. [005.06](06-pressure.md) tests reciprocal pressure on Pepper’s moving shoulder before adding the outer layers.

## Prove the method on one shoulder

1. **Check the joints first.** Lock the blade and upper arm, then flex the elbow. The triceps insertion must stay on the ulna and its tendon must travel around the elbow. Hold the elbow still and move the blade over the ribs to check clearance and attachment paths independently.
2. **Test a volumetric solver in Blender.** Use [near-incompressible muscle with active fibres](https://graphics.stanford.edu/papers/fvm_sig03/) as a reference. Compare passive and active tissue at the same pose, then add a second contacting muscle, fascia, fat and skin. Verify that changing one layer visibly affects its neighbours. Repeat with smaller time steps and finer elements to check convergence.
3. **Run one stride.** Settle the tissue before frame 27. Simulate through 59 and compare with the baseline from the same cameras at full and quarter speed. Inspect the bare surface and the coat before extending the method. If the skin still pinches, isolate the first layer where the contour fails.
4. **Keep the entire workflow in Blender.** Author the character live, solve and bake inside Blender, and keep inputs, settings and rebuild tools in the file. Changing a pose must invalidate stale playback. Rebuild one edited pose sequence and verify the change survives reopening. Record solve time and memory.

## Acceptance

1. Compare neutral, reach, support, toe-off and swing from both sides and the front. Scrub a separate deep crouch and a long reach outside Stroll. The blade passes beneath the skin, the armpit fold releases, and the thigh keeps a continuous contour into the flank. No frame-specific sculpt should be needed to pass these poses.
2. Show the marked patch moving relative to the blade and the muscle surface. Improve the frame 34 and 37 area ratios against the baseline. Plot local stretch in both directions and check adjacent chest and flank patches for displaced compression. A natural fold may hide surface area from the camera. Do not force the mesh to stay at exactly 100%.
3. Report worst local and whole-muscle volume errors, attachment drift and contact depth through the stride. Set numerical tolerances from the convergence test before extending to the full body. Check for inverted elements, tissue breakthrough, skin crossings and unstable motion between frames.
4. Verify all 96 Stroll frames with Travel on. Preserve [004’s contacts and prints](../../done/004/ticket.md#verification), pad placement and groom binding. With Travel off, check both surface position and velocity across frames 1 and 97 after settling.
5. Reopen the saved character and the [updated reel](../../../src/Pepper-reel.blend). Review 1080p videos showing the layers in motion, matched close-ups before and after with and without fur, and the final reel. Store proofs and verification here.

## Verification

Start with the [15-second reel](005-19-reel-1080p.mp4), the [matched before and after](005-18-comparison-1080p.mp4) and the [layer cutaway](005-18-layers-1080p.mp4). All are 1920 × 1080 at 24 fps. [Pepper.blend](../../../src/Pepper.blend) opens on frame 38 with Travel off. Show `04 Groom` in the Outliner for the coat. [Pepper-reel.blend](../../../src/Pepper-reel.blend) has a separate local copy with Travel on and the original soundtrack.

The dispatch board records local jj change IDs. The two checkpoints passed at [06](06-pressure.md) (`6bc7ce85`) and [12](12-stride.md) (`7aecb2ea`). [17](17-body.md) produced the fixed body at `75c82524`. [18](18-regression.md) accepted it at `9141d2d2` after independent checks against `37673661`. The two files share body bank `e8c161bbc074`.

1. **Motion and shape.** Neutral, extension, stance, lift and swing passed on both sides and from the front. The left fold closes near 40 and releases by 43. The raised thigh blends into the flank. The [range study](005-17-range-1080p.mp4) covers a deep crouch and both extended reaches. A visible neck bend relaxes during recovery. The [ventral transition](005-17-underside-1080p.mp4) was corrected across the motion. There are no pose-specific sculpts.
2. **Skin movement.** The 200 fixed triangles retain 91.10% at 34 and 90.42% at 37, up from 60.34% and 54.24%. Absolute area at 37 rose from 0.03462 to 0.05625 BU². The [two stretches](18-strain.png) show some recovery comes from transverse stretch. Moderate compression covers more chest and flank, while [severe compression](18-distribution.png) decreases on all four patches. The [patch centre](18-track.csv) travels up to 37.61 mm relative to the blade and 18.93 mm relative to the long triceps.
3. **Physical checks.** Across all three strides, [independent limits](18-limits.csv) give peak volume errors of 4.768% locally and 0.09744% per muscle against 7% and 0.1%. Interpolated attachment drift peaked at 0.0004483 BU against 0.0005. Penetration depth was zero. No inverted elements or skin crossings were detected. Sweep tests use eighth-frame chords for rigid motion. The assumed scale is 0.125 m/BU. Drives and tissue parameters are estimates. The [pressure study](005-06-refit-1080p.mp4) confirms two-way motion. Contact forces are sensitive to mesh resolution.
4. **Walk.** With Travel on, 96 frames and intervening quarter frames reproduce the [contact schedule](18-summary.csv). The largest measured print offset is 0.001831 BU against 0.012. The 22 pads, 18 claws and four groom bindings pass. Travel off gives exact position closure at 1 and 97. The largest one-sided velocity difference remains 1.891064 BU/s on the same hind paw. The existing linear keys reverse abruptly. Upper-arm reversals are stronger, with no distinct pop at the wrap.
5. **Reopen and render.** [Reel verification](19-reel.md) compares both reopened files. The reel retains the original five cuts, light rig, Meow animation and packed audio. Its body matches all 23,917 solved IDs. The facial strip plays at a different time from the character file. This changes neck boundary inputs on rebuild. The [join](19-seams.csv) passes on all 360 final frames.

### Editing the walk

Key the existing rig. Select `Tissue | Body` for Playback, Activation, Status and Valid. A watched key change bypasses stale playback. In the Text Editor run `Tissue Rebuild` with Alt-P. Rebuild explicitly after editing constraints, handles, rest geometry or embedded sources. Keep the loop closed and shoulder to wrist distances strictly between 0.03 and 1.31 BU. [The edit and restore test](17-body.md#rebuild-and-playback) covers changing a key and reopening the result.

The 385-sample full build took 52 minutes 16 seconds. Peak Blender process memory was 6.38 GiB. Four-thread evaluation with the groom visible measured 2.32 fps during concurrent tests. Use the videos to judge real-time motion. Neither saved file needs the draft directories or automatic script execution for playback.
