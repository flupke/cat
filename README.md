# Inside Pepper

[![Inside Pepper. A black kitten walks, then a moving cutaway reveals the bones, muscles and connective tissue under the coat.](media/Inside-Pepper.gif)](https://flupke.github.io/cat/)

**[Watch the film](https://flupke.github.io/cat/)** · [37 research clips](https://flupke.github.io/cat/#research) · [Frame lab](https://flupke.github.io/cat/#lab) · [Original MP4](https://github.com/flupke/cat/raw/refs/heads/main/media/Inside-Pepper.mp4) · [Render it yourself](#render-the-film)

Pepper is a black kitten built in Blender. One stride takes 32 frames. Watch the toes at 0:12, the coat open at 0:16 and the shoulder blade slide under the skin at 0:45. At 0:52, the film pauses on the pose that made us rebuild the shoulder.

## How a black cat turned into a physics project

> cool but it's just spheres can we have skin and fur on top?

That was the first review of the walk. I was working with Codex in Blender, orbiting the model while it changed. The spheres became a continuous surface. Strands replaced the plastic look. The little white spheres we'd put in the eyes as highlights gave way to actual reflections of the studio lights.

The mouth looked like a black moustache. We gave Pepper a jaw, lips, teeth and a tongue, then tried dragging the controls. The whisker roots wandered across the muzzle. A still render could hide that. Moving the rig by hand made it obvious.

I'm a programmer. I wanted another person to be able to open the file and understand how it worked without reading our chat. We [organized the controls and kept the alternate walks](tickets/done/001/ticket.md), then started saving a proof with each change. Eventually the most useful review tool was a loop at quarter speed.

> volumes are not conserved and legs deform like spaghetti in some poses

The [foreleg](tickets/done/002/002-foreleg.png) bent in one long S. We separated the wrist from the elbow and checked cross sections as the arm swung. The next question was whether Pepper looked like a cat carrying its own weight.

We kept the oversized eyes and studied [how cats walk](tickets/done/003/ticket.md). The pelvis leads. The shoulder blade rises over the ribs during support. A hind paw lands in the print left by the front paw. At floor level we found another giveaway. The [paws](tickets/done/004/ticket.md) lifted as solid blocks. Now the pads flatten under load and the outer toes let go first.

### Frame 37

The silhouette looked better, but a dark notch still formed behind the left foreleg. We marked [200 triangles](tickets/done/005/left-axilla.csv) and added up their areas in 3D, including the ones hidden in the fold. At frame 37 the patch had lost almost half its area. Turning off the old muscle bulges barely changed that.

| Area relative to the same patch at frame 27 | Frame 34 | Frame 37 |
| --- | ---: | ---: |
| [Before](tickets/done/005/01-strain.csv) | 60.34% | 54.24% |
| [With sliding skin](tickets/done/005/18-strain.csv) | 91.10% | 90.42% |

One [spring prototype](tickets/done/005/ticket.md#blender-proof-of-concept) got to 89.3% on that same pose. It also produced **1,190 pairs of crossing triangles**. We threw it out.

We tried the harder problem in a [separate Blender file](src/Tissue-PoC.blend). Push two muscles together and they can pass through each other. Stop that and a muscle can still fold through itself. After both checks worked, we held the bones still and [drove one head of the triceps](tickets/done/005/06-pressure.md). Its neighbour moved. That was the first sign that pressure could travel through the model.

For [the full build](tickets/done/005/ticket.md), agents worked in parallel on anatomy, the solver and independent checks. One session integrated changes into the live Blender file. We tested one shoulder for a full stride before extending the method across the body.

![A section through Pepper during a stride. The intact head, paws and tail surround the exposed shoulder, rib cage and hip.](media/Inside-Pepper-cutaway.png)

At **0:29** the cut moves down the body. The [section script](film/section.py) splits each triangle where the plane crosses it. We staggered the cuts so you can see blue skin, gold fat and teal fascia at once. The gold surface sits between the two [baked tissue surfaces](tickets/done/005/09-fascia.md). White marks the tendon regions of each muscle. The rib cage is a single collision shape.

## What worked, and what still bothers us

**The coat follows the skin.** The controls prescribe the walk. The simulation solves the tissue motion over 25 rigid supports and 40 muscle groups. Fascia spreads tension, fat changes thickness and the skin slides. At 0:45 the mint dot shows where the patch would go if it stuck to the shoulder blade. The orange dot follows the skin. The two separate by [up to 37.6 mm](tickets/done/005/18-track.csv) in 3D at our assumed scale of 125 mm per Blender unit.

**A good total can hide a bad local result.** The [independent walk checks](tickets/done/005/18-regression.md) found no penetration or skin crossings at the tested samples. Peak whole-muscle volume error was 0.097%, yet one small element changed by 4.77%. Some of the recovered skin area comes from [stretch in the other direction](tickets/done/005/18-strain.png). There's still a visible bend in the neck during a deep crouch.

**It costs time.** The [full rebuild](tickets/done/005/17-body.md#rebuild-and-playback) took 52 minutes 16 seconds. Playback with the coat visible measured 2.32 fps during concurrent tests. Muscle activation is an estimate, and refining the mesh nearly halved the predicted peak contact force in one test. We trust the direction of the interaction more than the force reading.

## What we'd try next

1. **Turn a corner.** A straight loop lets the left and right sides trade jobs predictably. A tight turn would test the planted paws and the inside shoulder under different loads.
2. **Make edits cheaper.** Rebuild only the affected interval, then compare its resting state and velocity with a full solve before reusing the rest of the walk.
3. **Test a landing.** Start with a low step and measure pad compression, shoulder travel and the time it takes the coat to settle. Check the contact forces again at a finer resolution.

## Open Pepper

Fetch the Git LFS objects first. Open [Pepper.blend](src/Pepper.blend) in Blender 5.2.3 and scrub Stroll from frame 27 through 59. Enable `04 Groom` in the Outliner for fur. Toggle Travel on `Pepper Rig` to see the paw prints line up. Playback works with automatic Python execution disabled.

The [original demo reel](src/Pepper-reel.blend) has its own character copy. The film above uses fresh Cycles renders from the character and the [earlier revision](film/Pepper-before.blend). Its cameras, lights and section planes exist only in the background render processes.

## Render the film

Use Blender 5.2.3, Python 3.11 or later with NumPy, Pillow and SciPy, FFmpeg with libx264, and Fontconfig with Noto Sans, Noto Serif Display and Inconsolata. Run these commands from the repository root.

```sh
# Inspect a single 4K frame of the shoulder
python3 film/render.py --height 2160 --frame 881

# Render the full film and the animated README preview
python3 film/render.py --height 1080 --preview

# Render a native 4K master
python3 film/render.py --height 2160
```

[The renderer](film/render.py) defaults to OptiX. Use `--device CPU` for a CPU render. [Cycles](film/studio.py) traces 32 to 160 samples per pixel with adaptive sampling and denoising. The height scales the cameras' output, comparison panels, type and charts together.

Outputs go under `renders/`. Rerun the same command after an interruption to reuse completed frames. Changing the resolution, device, Blender inputs or scene scripts selects a new cache. The [edit](film/edit.py) and [original score](film/music.py) can change without retracing the shots.

## Preview the site

The site source lives on [`gh-pages`](https://github.com/flupke/cat/tree/gh-pages/site). With that branch and the original videos available locally, run `python3 site/build.py` from the repository root. FFmpeg and FFprobe generate seekable H.264 copies and WebP stills. Open `renders/pages/index.html` to preview the result offline. The [Pages workflow](https://github.com/flupke/cat/blob/gh-pages/.github/workflows/pages.yml) publishes this directory on pushes to `gh-pages`.

[The clip index](https://github.com/flupke/cat/blob/gh-pages/site/clips.csv) pairs each video with its viewing notes and poster time in seconds. The frame lab reads the original and revised strain measurements and the blade tracking data from ticket 005. If you recut the film, update the chapter frames in [the player](https://github.com/flupke/cat/blob/gh-pages/site/player.js) and the comparison frame offsets in [the build script](https://github.com/flupke/cat/blob/gh-pages/site/build.py).
