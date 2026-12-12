# 003 Make Pepper carry weight and move like a cat

Keep [Pepper's current design](../../done/002/Pepper-reel-HQ-1080p.mp4#t=3), including the large head, expressive eyes, short muzzle and body proportions. *Puss in Boots* is a reference for the balance between stylization and believable movement. Keep Pepper's own features and silhouette.

Refine the functional anatomy and animation of Stroll in [Pepper.blend](../../../src/Pepper.blend). In a relaxed, level walk, we should be able to tell which paws carry the body, how the shoulders and hips move over them and when each paw releases. Adjust joint placement, muscle attachments, deformation and timing where the motion calls for it. Fit those mechanics to Pepper's existing proportions.

## Implementation priorities

Start in Blender with one existing Stroll stride, from right hind touchdown to the next right hind touchdown. With Travel on, capture fixed side and front views and mark each paw's contact and release. Compare those phases with the [extended walk, S2](walk-extended-s2.mp4) using the guide below. Record the clearest differences here before editing. Keep what already works, especially the [stationary paw plants and hind paw placement verified in 002](../../done/002/ticket.md#verification).

Work through the differences in this order. Try the existing controls first. Change the rig or deformation where the controls cannot produce the observed motion.

1. **Shoulders.** Check how the shoulder blade moves against the ribs as the chest passes over a planted forepaw. This sets the reach of the whole foreleg. Fix any missing shoulder travel before compensating at the elbow or wrist.
2. **Spine and pelvis.** Follow the shift of support from one side to the other. Compare the rib cage and pelvis from the front and side. Their relative motion should show how weight reaches each supporting leg, even with the skeleton hidden.
3. **Paws.** Once the body moves convincingly over its supports, refine wrist clearance, hind-leg compression and toe roll. Keep the contact point steady as the rest of the paw lifts. Recheck the front prints after any timing change.
4. **Head and tail.** These depend on the shoulder and pelvis timing. Check that the head stays steady as the shoulders alternate beneath it, with the slight rise and sway described below. Keep Pepper's raised tail and check that its curve responds smoothly from the moving pelvis to the tip.

Before extending the changes to all three strides, play the original and revised stride side by side at normal speed with the coat visible. Check whether you can tell which paw takes the weight and when it releases. If that is unclear, revisit the contact timing and torso motion before polishing individual joints. Use slow motion to compare specific events with S2.

## What moves under the coat

![Domestic shorthair in profile with one wrist folded and the opposite forepaw supporting the chest](tabby-profile.jpg)

| Reference | What to compare on Pepper |
| --- | --- |
| [Profile](tabby-profile.jpg) and [front view](walk-front.jpg) | In profile, compare the folded wrist of the swinging foreleg with the loaded leg opposite it. From the front, follow the supporting paw up to the shoulder and check where the chest sits over it. |
| [Supplied Cats.com drawing](cats-com-skeleton.png) and [Holding's numbered skeleton](holding-skeleton.jpg) | Locate the shoulder blades against the ribs and the pelvis at the base of the spine. Track how the neck, rib cage, lower back and pelvis move relative to one another as support changes sides. Follow the tail from its root. |
| [Body muscles, fig. 68](muscles-68.jpg) | Find the broad back muscle **m**, triceps **k/l** and outer thigh **t** in [Pepper's muscle layer](../../done/002/Pepper-anatomy-1080p.mp4). Watch how the skin slides over these masses as the upper arm moves past the chest and the thigh folds toward the belly. |
| [Foreleg, fig. 75](forelimb-75.jpg) | Follow the shoulder blade as the paw reaches. Check that the elbow and wrist bend independently to clear the floor, then the paw opens for contact. |
| [Hind leg, fig. 90](hindlimb-90.jpg) | Trace the forward knee and backward ankle (hock). Watch both joints yield as the paw takes weight, then follow the raised heel as the body rolls over the toes. |

## How to read one stride

Scrub **00:04 to 00:07** in the [extended walk, S2](walk-extended-s2.mp4) and the [crouched walk, S1](walk-crouched-s1.mp4). Both cats travel at the same speed. Compare clearance under the chest, leg flexion and the interval between hind and front contacts on one side. The camera recorded 125 frames per second. Use the counter in the picture for elapsed time. The files play in slow motion. [Bishop, Pai and Schmitt, 2008, videos S1 and S2](https://doi.org/10.1371/journal.pone.0003808) (CC BY).

1. **Mark the contacts.** Start on right hind touchdown, then right front, left hind and left front. End at the next right hind touchdown. Draw a bar for each planted paw as in [Frigon et al., fig. 1](https://pmc.ncbi.nlm.nih.gov/articles/PMC4044364/#F1). Check where two or three bars overlap.
2. **Check the pace.** At 0.72 m/s, five cats averaged 64% of a stride in stance per forepaw and 60% per hind paw. That works out to roughly 20 to 21 front and 19 rear frames in a 32-frame stride. Use those means as a comparison at a similar speed. [Klishko et al., table 3](https://pmc.ncbi.nlm.nih.gov/articles/PMC4137248/#T3).
3. **Watch the shoulders.** Relative to the ribs, the upper scapular pivot rises to a peak halfway through stance and sinks lowest halfway through swing. The shoulder socket moves back during support and forward during reach. Look for the rolling shoulder under the coat. [Boczek-Funcke et al., X-ray study](https://pubmed.ncbi.nlm.nih.gov/8714697/).
4. **Follow the head.** In a straight walk the head rises twice per stride, peaking late in each foreleg swing, slightly after the shoulders. It sways side to side once per stride. Compare the nose and shoulder paths from the side and front. [Head movement during walking in the cat](https://pmc.ncbi.nlm.nih.gov/articles/PMC4986613/).
5. **Follow the hind toes.** The knee and hock yield under weight just after contact. As the body passes the paw, the base of the toes becomes the final pivot before lift. Check the changing foot angle against a fixed floor mark. [Kuhtz-Buschbeck et al., X-ray study](https://pubmed.ncbi.nlm.nih.gov/7952299/).

Use S2 as the starting point for Stroll. Read the top row of [Muybridge's plate 716](muybridge-716.jpg) from left to right for the shift from support to reach. The crouch in S1 and the gallop in later rows of the plate are for comparison only.

## Acceptance

1. Compare the original and updated Pepper in the same neutral pose from the side and front. Preserve the character's proportions and facial design.
2. In Blender, mark touchdown, mid-stance, toe-off and mid-swing for each paw over one Stroll stride. Compare contact order and overlap with the studies above. Match poses by phase, allowing for Pepper's stride length and pace.
3. Replay that stride with the skeleton visible, then with the coat visible. From the front, the chest shifts over the supporting limbs and the head follows the shoulders with a slight delay. From the side, the shoulder blade glides, the elbow and wrist fold separately, and the knee and hock absorb weight before the hind paw rolls off the toes. These actions should read through the coat.
4. Check all three strides with Travel on. Planted paws hold their ground through weight transfer and hind paws land in the front prints. Check for skin crossings, muscle breakthrough and detached fur or pads. With Travel off, frames 1 and 97 match.
5. Reopen the saved character and verify the rig and groom. Update [the reel's character copy](../../../src/Pepper-reel.blend) and review 1080p proofs from the side and front at normal speed and in slow motion. Link the comparisons and results here.

## Image credits

- [Black mackerel tabby](https://commons.wikimedia.org/wiki/File:Black_mackerel_tabby_DSH_%28no_background%29.jpg) by Bhaskaranaidu, background removed by YukiKoKo, [CC BY-SA 3.0](https://creativecommons.org/licenses/by-sa/3.0/). [White cat approaching](https://commons.wikimedia.org/wiki/File:A_white_cat_walking_towards_the_photographer.jpg) by Martin Vorel, CC0.
- Cats.com skeleton supplied with this ticket. [Skeleton of a cat](https://commons.wikimedia.org/wiki/File:Skeleton_of_a_cat.jpg) by R. E. Holding, from Frances Simpson's *The Book of the Cat*.
- Reighard and Jennings, *Anatomy of the Cat*. The original captions identify each muscle in [fig. 68](https://www.gutenberg.org/cache/epub/58394/pg58394-images.html#Fig68), [fig. 75](https://www.gutenberg.org/cache/epub/58394/pg58394-images.html#Fig75) and [fig. 90](https://www.gutenberg.org/cache/epub/58394/pg58394-images.html#Fig90).
- Eadweard Muybridge, [*Animal Locomotion*, plate 716](https://commons.wikimedia.org/wiki/File:Animal_locomotion._Plate_716_%28Boston_Public_Library%29.jpg), 1887. Boston Public Library.

## Before editing

Fixed side and front, Travel on, frames 27 to 59 at 24 fps. Each column spans one frame starting at 27. A filled bar includes contact up to the toe-off boundary.

```
         27      35      43      51      59
RH       ###################.............  27 to 46
RF       ......###################.......  33 to 52
LH       ###.............################  11 to 30, 43 to 62
LF       #########.............##########  17 to 36, 49 to 68
```

The six-frame hind-to-front delay gives alternating three- and two-paw support, with 19/32 frames per paw. That is close to the guide's hind mean and a frame short of its front range. Keep the sequence and the prints. In S2 the wrist tucks under a high chest and opens into reach (counter about 1.40 to 1.49 s). The opposite leg carries the chest through the pass. S1 stays lower with more sustained flexion. The far feet overlap in S2, so the counter is a phase reference, not a precise duty factor measurement.

Pepper already sweeps the socket back. The right blade top barely rises against the ribs in support (2.159 to 2.164 in chest-rest coordinates) and peaks during swing (2.212 at 57). The chest starts returning toward the other side before mid-stance, the nose drops into contact, and the rear heel settles only 0.016 units over the first four frames. The front foot tips, but local carpus pitch stays at zero. Prioritize the blade and rib cage, then separate the wrist fold from toe roll.

## Verification

Reviewed the [neutral pose and original versus revised stride](Pepper-comparison-1080p.mp4) from both views at 24 fps and quarter speed. The neutral skin coordinates match exactly. The existing controls gave enough travel to keep Pepper's face, proportions, rig and groom. I kept the original contact timing and toe roll to preserve the prints.

The [skeleton and coat replay](Pepper-support-1080p.mp4) follows the timeline markers in [Pepper.blend](../../../src/Pepper.blend). Events outside frames 27 to 58 wrap by one stride.

| Paw | Touchdown | Mid-stance | Toe-off | Mid-swing |
| --- | ---: | ---: | ---: | ---: |
| Right hind | 27 | 37 | 46 | 53 |
| Right front | 33 | 43 | 52 | 27 |
| Left hind | 43 | 53 | 30 | 37 |
| Left front | 49 | 27 | 36 | 43 |

The right blade now peaks against the ribs at 42 to 43 and sinks at 58 to 59. Chest sway increased from about 0.094 to 0.173 units across the stride. The pelvis shifts first, the wrist folds independently of the elbow and the nose peaks at 30 and 46, two frames after the chest. The raised tail follows the pelvis. From 27 to 31, the right knee bends another 14 degrees and the hock another 35 degrees before push-off.

Reopened both files in Blender 5.2.3 with automatic scripts disabled. The [updated reel](../../../src/Pepper-reel.blend) has the same Stroll keys and muscle deformation setup. Reviewed the [first three strides](Pepper-reel-stroll-1080p.mp4) and sampled the later camera cuts.

- With Travel on, no skin crossings or muscle breakthrough in 96 frames. All 22 pads and four grooms stayed attached. No invalid drivers.
- At the [floor marks](Pepper-support-1080p.mp4#t=17), the hind paws replace the forepaws with the original 0.012-unit center offset. During stance the second toe base moves less than 0.000001 units along travel and vertically, with 0.0019 units of lateral toe spread.
- With Travel off, frames 1 and 97 match exactly for skin, muscles, groom, pads and claws.
