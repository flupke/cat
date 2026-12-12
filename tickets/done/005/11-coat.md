# 005.11 Bind the render mesh and groom

[Dispatch board](ticket.md#dispatch-board) · [Shared contract](ticket.md#shared-contract) · Inputs from [07](07-bake.md), [10](10-skin.md)

Deliver the transfer from the solved patch to the original render skin and groom. Keep the point order used by [the axilla measurement](left-axilla.csv).

1. Map the patch to render vertices in rest space. Define a boundary band with explicit ownership and weights. Track hair root coordinates on their original surface. Check seam motion in close-up.
2. Trace old armature, shape key and modifier contributions. Bypass their direct influence where the solved patch owns the surface. Keep existing face, distal leg, paw and tail paths intact. Preserve a repeatable comparison with 01.
3. Drive the patch through 07. Change one old bulge control with solved positions fixed, then move the solved surface with the old control fixed. Compare bare and groomed playback at the seam in both tests.

## Acceptance

The solved interior follows only the new result, the boundary has no double motion or crack and unaffected controls still work. Verify vertex IDs, all four groom bindings and sampled root offsets after reopening. Supply the transfer and legacy influence masks to 12 and 17.

## Failed checks

Rig at `a881a905`. A 12-edge taper alone left 70 intersecting pairs at 39. The 09 selection reaches onto the head and thigh and the rear border differs by up to 0.367 BU. Preserve those boundaries and solve the transition. The subsequent eight-muscle fixture exposed the carrier normal test error in 10 at 37.75 through 39.5. Use the corrected test and renew the fixture after upstream checks.

## Failed check

Rig at `77a795d7`. The 84-key refit had no intersections but relocated compression. At 58.5 the medial triangle 36824,37321,36822 retained only 0.211 area versus 0.719 on 01. At 37.75 minimum stretch on 38001,37902,37897 fell from 0.612 to 0.179. Improve the collar and medial transition before integration.

## Failed check

Rig at `6651707f`. The revised transfer passed the 167 reopened crossing and root transfer checks and corrected the medial pinch. In the oblique bare render from 36 to 41 a small ridge remains on the underside of the seam. The adjacent flank also retained 62.9% of 27 area at 43 versus 75.0% on 01. Check curvature and strain through the transition while keeping the core independent.

## Verification

Reopened the 84-key two-head fixture with scripts disabled. [Transfer and groom checks](verify_bind.py) passed at 167 keys and midpoints. The 6,149 stable addresses split into 1,185 fully independent core vertices, 4,389 transition and 575 rim. Use `bind.mapping` for the masks, `bind.adapt` for transfer and `bind.rebuild` for upstream capture. The seam solves against the current pre-tissue stack. Head, paws and tail retain motion. [Saved results](11-reopen.txt) include all 919,486 roots at 15 poses or control states, with worst component offset 4.77 × 10⁻⁷ BU and maximum transfer error 5.37 × 10⁻⁷ BU including Travel.

In the [bare and groomed control study](005-11-transfer-1080p.mp4), a legacy bulge moved the original by 0.034200 BU, the seam by 0.006857 and the core by zero. The independent lift moved the core 0.020872 and the seam 0.012666 BU. At 37, the [underside profile](11-silhouette.csv) peak four-pixel chord sag fell from 2.97 to 0.98 px. A shallow fold remains near 36 and 37. [Adjacent strain](11-strain-v5.csv) shows flank area at 43 retaining 77.98% versus 75.0% originally. Rebuild took 96.59 s. Repeat the checks with the complete muscles in 12.
