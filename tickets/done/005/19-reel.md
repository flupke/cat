# 005.19 Update the reel and close 005

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [18](18-regression.md)

Finish [parent acceptance item 5](ticket.md#acceptance) on the reviewed character revision. Only the supervisor edits [Pepper-reel.blend](../../../src/Pepper-reel.blend) and closes 005.

1. Preserve unsaved work before switching files through live Blender MCP. Update the reel’s own character copy. Retain the reel cameras, cuts, lighting and timing. Save it from the live session.
2. Reopen both files and compare the approved character with the reel copy. Check controls, sampled motion, embedded rebuild sources, playback data, material settings and groom bindings. Inspect later camera cuts as well as the walk.
3. Render and review the complete 1080p reel at normal speed. Link the final reel, layer studies and matched comparisons by filename in the parent verification section. Record results for all five acceptance items, the approved revision and remaining limitations.
4. Once all results pass, complete the board and move the entire 005 directory together. Recheck relative links, commit locally with jj and verify the working copy is clean. Share each final video’s absolute path from the done directory.

## Acceptance

Both saved files reopen and show the approved deformation without draft dependencies. All 19 rows and the parent have evidence, the reviewed videos travel with the ticket and local jj reports a clean working copy. A changed character returns to 18 before release.

## Verification

Reel updated live from approved character `75c82524` after independent acceptance at `9141d2d2`. Original reel SHA-256 `56b021fb47310dc30b22bc42c0de8d8e638cfb23187402308ddd233fc4a5f261`. Both files were clean before switching. Reopened each with automatic script execution disabled. The reel contains its own supports, controller, watched reference, surface samples, lookup map, inputs, physical layers and rebuild texts. No links to a blend library or drafts.

[Reopened fingerprints](19-reopened.json) and the [character](18-character.json) agree on Stroll, bones, skin rest positions and triangle order, all four groom bindings, render material assignments, embedded sources, input payload, layer bytes and sample coordinates. [27 detailed checks](19-comparison.txt) include both sides of the cuts and fractional times 37.125 and 40.75. All solved coordinates match the character. The guard remains enabled and drivers valid.

The [complete replay](19-frames.csv) matches the [original reel](19-original.csv) on all 360 rig poses, unaffected skin positions, camera matrices, focal lengths and lights. Each frame checks the 23,917 tissue positions against the active samples plus Root translation. Peak difference 0.000000954 BU at 360 from coordinate rounding. See [file and sound hashes](19-reopen.txt).

### Facial timing

A new capture of the first cycle produces a different input digest in the reel. The only array that changes is `bone:boundary`, the legacy skin positions used to blend into the fixed controls. The original [Meow timings](19-meow.txt) are 1 to 33 on the character and 210 to 242 on the reel. At 16 the jaw angle is 0.44 radians on the character and zero on the reel. At 226 the character jaw is at zero and the reel jaw is at 0.422 radians. The solved body and original facial performance are both retained.

The [quarter-frame comparison](19-boundary.csv) found differences only on 87 samples between 5.25 and 26.75. Largest vector change 0.000582 BU on jaw-weighted neck vertex 42564 at 16. The largest single coordinate change was 0.000568 BU. All other inputs match. Rebuilding in the reel will sample its own facial timing. Preserve this distinction when comparing hashes.

[All 360 rendered poses](19-seams.csv) were checked again at the actual junction, including the 947 fixed vertices of the columns. Maximum displacement from the stored shell after removing Travel was 0.0005863 BU (0.0733 mm) at 225. Peak on solved columns was 0.00000108 BU. The edge triangles ranged from 0.438 to 2.027 in principal stretch with minimum area ratio 0.4449. Minimum column Jacobian 1.834 × 10⁻⁷ at 213. Fat volume drift peaked at 0.000619% at 303 against 0.05%. No edge crossings or inner to outer intersections.

### Video

Rendered [the complete reel](005-19-reel-1080p.mp4) from the reopened file in Cycles at 1920 × 1080 with up to 64 samples, adaptive threshold 0.012, denoising and a fixed seed. The saved production settings are untouched. Preserved the original 48 kHz stereo track, encoded to AAC. [Stream review](19-review.txt) and [frame checks](19-film.csv) cover timing, decoding and comparison with all 360 source frames. The four largest picture changes land at cuts 81, 129, 193 and 259. The walk opens into the planted paw close-up, the coat stays attached as the camera moves past the tail, the face opens and closes cleanly and the title fades in on the last shot. Video and sound both start at zero and end at 15 seconds. The decoded stereo channels correlate 0.99988 and 0.99996 with the packed sound.
