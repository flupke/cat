# 005.07c Cycle settled playback through later cuts

[Dispatch board](ticket.md#dispatch-board) · [Playback](07-bake.md) · [Shoulder](12-stride.md)

The saved reel includes five cuts through frame 360. Stroll cycles every 96 frames, while 07 bypasses the tissue after the last baked frame. Extend full-cycle playback without wrapping Root travel or repeating short edit studies.

## Acceptance

Test a closed cycle across 97 and 193, fractional scrubbing and the last shot at 360. Check Stroll edits invalidate later cycles. Reject mismatched endpoints. Reopen with automatic scripts disabled. Leave the reel unchanged until 19.

## Verification

The live file contains `cycle.closed` and `cycle.repeat`. The current 27 through 59 shoulder bank retains its original input digest and range. For 17, check the raw seam against the limits in 12 first. Publish identical endpoints on 1 and 97, extend each pulse with zero values to cover the same period, then cycle the shape channels. The validity guard still checks the rig and settings. Short ranges keep their ordinary bypass.

Reopened the live save with scripts disabled and ran the [strip test](verify_cycle.py) in memory at 385 keys. The [30 samples](07c-reopen.txt) include jumps, fractional frames on either side of the wrap and all later cuts. Maximum discrepancy 0.000000233 BU at 209.875 with Travel off and 0.000000955 BU at 242 with Travel on. A changed endpoint was rejected. Moving Front.L at 35 disabled the result at 360, and restoring the key enabled it. No fixture persisted. Verify again on the final body in 17.
