# Reviewer notes - Denver pavement treatments and condition

Thesis (recorded before analysis, from the 2026-12-19 pick): what condition Denver's streets are in, segment by segment, and whether the fix schedule recorded in the same inventory is aimed at the worst of them.

Claims most likely to be challenged:
- The 1,218 blank Committed_Year figure: a reader may argue the field is filled in planning cycles and a blank is not an unscheduled street. The brief states that alternative in full and dates the pull.
- Past committed years (208 Poor-or-worse segments): the brief does not claim the work was or was not done; the rating carries no date in this layer.
- Neighborhood, 311, and crash claims from the original lead are NOT in this brief: the layer has no neighborhood field and no join was performed. That is the package's largest scope reduction from the pick, recorded here and in verification.md.

Methods checks that could not be completed:
- Neighborhood distribution: not possible from this layer alone without a spatial join, which was not performed in this run.
- 311 complaint and crash-layer joins proposed in the lead: not performed in this run.

Surprising finding:
- 5,156 segments carry both a blank rating and a blank pavement class, and Good-rated segments carry more past committed years (4,637) than any other group, which is why the brief treats Committed_Year as a planning field as recorded, not as a repair promise.

Agency flag: the brief names DOTI in Who can act, in operational terms only, with no characterization of motive or competence.
