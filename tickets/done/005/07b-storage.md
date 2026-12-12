# 005.07b Store large rebuild inputs

[Board](ticket.md#dispatch-board) · Split from [07](07-bake.md) during the [11](11-coat.md) trial.

Publishing the 84-key shoulder took over 100 seconds after solving. In Blender, a single 1.25 MB text line alone took 13.37 seconds to write. Keep the payload in the file, read existing bakes and verify lossless reconstruction with a full-size shoulder input.

## Verification

Embedded 1,024-character Base64 lines and kept the single-line Base85 reader. The old 1,250,000-character line took 13.37 s to write versus 0.00127 s wrapped. In live Blender the 35,083,812-byte shoulder fixture took 0.712 s to encode and store. [Reopening](07b-check.csv) returned identical bytes in 0.089 s. The full 07 strip rebuild carrying the same input finished in 9.29 s and read back exactly. Legacy decoding passed. Removed the temporary test payload before the final save. The line format increases encoded size by about 7%.
