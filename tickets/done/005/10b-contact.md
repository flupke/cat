# 005.10b Check skin across all shoulder groups

[Board](ticket.md#dispatch-board) · Split from [10](10-skin.md) during the [11](11-coat.md) trial.

The 09 two-head fixture passes 10. On the experimental eight-group envelope, 10 reported six reversals and 0.0005844 BU penetration at 38.25 before 11. Identify the first failing layer. Correct the physical transfer and check all actual and interpolated positions, thickness, self-contact and attachment without weakening the earlier checks. Repeat on the accepted 09b before the integrated stride.

## Verification

Keep `skin.pepper` and `sheet.solve`. Constrain the tangential step using signed area over the step interval. Five points needed shortening at 38.25 and three at 38.75. Earlier [pair](10b-pair.csv), [coupled](10b-coupled.csv) and [fold](10b-fold.csv) results were unchanged.

[Final support](10b-final.csv) and [wrap](10b-wrap-final.csv) had zero depth and no intersections. Worst interpolated gap 0.00029339 BU at 42.125. The smallest measured gap to the inner layer was 0.003595 BU at 45.5. [129 sweeps](10b-certified-final.csv) against the moving deep solids, inner layer and sheet found no flags. Minimum signed area bound 0.296799 at 48. Reconstruction error at most 5.09 × 10⁻¹⁶ BU. [Reopened check](10b-reopen.csv) repeated all 129 keys within 10⁻¹⁰ BU. The separate averaged carrier normal check had minimum dot 0.511 at 48 including midpoints. The 11 fixture is retired. Use the complete support in 12.
