# 004 Give Pepper rounder paws that soften under weight

Keep Pepper's big paws and the relaxed Stroll from [003](../../done/003/ticket.md#verification). At rest, each paw should read as one soft, rounded shape with four toes tucked together. In motion, you should be able to tell which paw carries weight just by watching the feet.

## What looks stiff

![Pepper in Stroll at frame 43, seen from the front and side](pepper-43.png)

At frame 43, compare the supporting right forepaw on the viewer's left with the raised left forepaw. Both have a broad, nearly level top and deep vertical grooves between similarly sized toes. From the side, the back of the paw drops almost straight to a long, flat sole. The wrist folds, but the paw keeps much of its boxy outline.

![Right forepaw leaving the floor at frames 49, 52, 54 and 55](pepper-release.png)

The paw already rolls. In the saved [Pepper.blend](../../../src/Pepper.blend) with Travel on, the right forepaw's main pad rises about 0.020 Blender units by frame 52. All four toe pads still touch the floor at 52 and all four clear it at 53. The right hind paw shows the same transition at 46 and 47. Look at how the toes and the mass above them change shape as the load comes off.

## References

| Study | What to look for |
| --- | --- |
| [Approaching cat](walk-front.jpg) | Zoom in on the planted white paw. Trace the curve from the leg across the tops of the toes. Notice how little of each toe boundary reaches up into the coat. |
| [Forepaw from below](forepaw-pads.jpg) | Follow the arc of the four small pads around the main pad. The middle pair reaches farther forward and the outside toes sit back. Check how that arrangement reads from above and in three-quarter view. |
| [Extended walk from 003](walk-extended-s2.mp4#t=4,7) | Scrub 00:04 to 00:07. Compare the angle of the paw as it leaves the ground, hangs under the folded wrist and opens for the next step. The footage is too coarse to time individual toes. |
| [Stadig and Bergh, fig. 4](https://doi.org/10.1177/1098612X14551588) | During walking, pressure shifts from the rear of the paw toward the front and inner side. Use this to guide where the paw yields and releases. Pressure alone cannot tell us the order in which the toes lift. |

## Implementation priorities

1. **Shape first.** Compare neutral, loaded and lifted front and hind paws with the coat on, then hide it to locate the hard edges. Round the transition from leg to paw, taper the outside toes and soften the grooves toward their roots. Keep the fuller forepaws, narrower hind paws and four readable toe tips. Check the pad placement from underneath.
2. **Take weight.** Work on one Stroll stride, frames 27 to 59, with Travel on. Start with the right forepaw at 33 and 43 and the right hind at 27 and 37. Let the paw settle slightly, widening through the toes as the pads compress. Keep volume above the floor and hold the supporting contact steady.
3. **Release and reach.** Follow the right hind through 46 to 53 and the right fore through 52 to 59. Let the main pad rise while the toes bend against the floor. Try letting the outer toes unload a little sooner. Let the toes gather in swing and open into the next plant. Avoid a visible ripple across all four toes.
4. **Review one stride.** Use the existing paw and toe controls first. Adjust skin weights, pad deformation or groom where the motion disappears under the coat. Compare with 003 at 24 fps before extending the change to all three strides. Keep the body motion, cadence and foot placements from 003.

## Acceptance

1. In matched neutral and mid-stance views from the front, side and three-quarter angle, the coat forms a rounded dome with a curved toe line. The leg flows into the paw without a shelf. Pepper keeps the same overall proportions.
2. At normal speed with the coat visible, each paw settles, bears weight, rolls off its toes and gathers in the air. At quarter speed, the last supporting toes bend and release smoothly. Check the actual pad surfaces against a fixed floor mark for sliding, hovering or sinking.
3. Check all 96 frames in Blender with Travel on. Preserve [003's contact order and overlap](../../done/003/ticket.md#before-editing) and the hind prints within 0.012 units of the front print centers. Check for skin crossings, muscle breakthrough, detached fur or pads and exposed claws. With Travel off, frames 1 and 97 match.
4. Update the character copy in [Pepper-reel.blend](../../../src/Pepper-reel.blend). Reopen both saved files and verify the controls and groom. Review and link 1080p videos here showing matched before and after close-ups at paw height from the front and side, a low three-quarter view of toe release at quarter speed and the updated full-body reel at normal speed. Record the results before moving the ticket to done.

## Credits

- Pepper frame crops from the front and floor-level renders for 003.
- [White cat approaching](https://commons.wikimedia.org/wiki/File:A_white_cat_walking_towards_the_photographer.jpg) by Martin Vorel and [forepaw pads](https://commons.wikimedia.org/wiki/File:OPUSZKI_KO%C5%83CZYNOWE_PRZEDNIEJ_%C5%81APY_KOTA_DOMOWEGO.JPG) by Jb957, both CC0.
- [Bishop, Pai and Schmitt, 2008, video S2](https://doi.org/10.1371/journal.pone.0003808), CC BY.

## Verification

Reviewed the [before and after close-ups](Pepper-paws-1080p.mp4) at 24 fps with the coat visible. The outer toes sit back and the grooves fade into the dome. From touchdown to mid-stance, the forepaw widens from 0.465 to 0.508 units and the hind paw from 0.427 to 0.467. The second toe pad compresses from 0.064 to 0.054. Each Front and Back control has a keyed Load property.

The [quarter-speed release](Pepper-release-1080p.mp4#t=2.5) aligns the two right touchdowns. The outside toes unload first. The central pair stay down through 46 behind and 52 in front. Planted pad contact centers moved less than 0.0004 units along travel. Floor error was below 0.000001 at whole frames and 0.00008 at quarter-frame samples during stance.

Reopened both files in Blender 5.2.3 and reviewed the [full 15-second reel](Pepper-reel-1080p.mp4). Stroll keys, paw geometry and all four grooms match between files.

- Travel on, frames 1 to 96. Body and paw control positions match 003. The same contact order gives 48 frames each of two- and three-paw support. Hind prints land within 0.0019 units by the mean of the five contact centers, with the original 0.012 control offset.
- No skin crossings, muscle breakthrough, detached pads or groom roots, exposed claws or invalid drivers.
- Travel off, frames 1 and 97 match exactly for skin, muscles, pads, claws and groom.
