# Verification - Denver pavement treatments and condition

## Pre-flight audit
Script: code/pull_and_build.py (pull + audit + stats in one run, 2026-12-20). Output: data/audit_output.txt.
- Zero/null sentinel handling: EstimatedOCR is a text field; blank stays "unknown" and is excluded from rated denominators (24,209 rated, 5,519 blank, sum = 29,728 total, asserted in code). Lane_Miles: null and zero values are counted in segment counts and contribute 0 to lane-mile sums only; no numeric sentinel is mapped into a rating bucket.
- Polarity / sentinel-filter check: no sentinel-based filter is used; the Poor-or-worse filter is an explicit text set (Poor, Very Poor, Failed) whose Counter is recorded in audit_output.txt. Sample: matched rows are exactly those three labels; excluded rated rows are Excellent, Good, Fair.
- Numerator/denominator unit agreement: every share is segments divided by segments in the same population, or lane-miles divided by lane-miles in the same population; the two are never mixed in one figure, and both bases are printed in the brief.
- Counter of unique values: audit_output.txt records Counter for EstimatedOCR, CCD_Treatment, PavementClassification, and Committed_Year for all 29,728 rows, recorded before any categorical filter was applied.
- Percentages on the Poor-or-worse group use the rated-segment denominator (24,209) and are labeled derived.

## Join hygiene
No join was performed. The layer carries no neighborhood field, so no neighborhood claim is made; the neighborhood, 311, and crash joins proposed in the original lead were not performed in this run and are recorded as incomplete checks in reviewer-notes.md. Physical scale: 29,728 GIS segments, 6,222.6 lane-miles total and 5,872.0 rated lane-miles, printed alongside segment counts. Internal control: the blank-rating group was cross-read against pavement class - 5,156 of 5,519 blank-rated segments also carry a blank class, consistent with a distinct unrated subpopulation rather than a filter artifact; and the OCR counts from the live pull were checked against the 2026-12-18 lead verification (29,728 segments in both; small count shifts in Fair, Good, and blank are consistent with the service's intervening edits, last edit at pull recorded in the layer metadata).

## Methods checklist
- Base rates and exposure: rated-segment shares and rated lane-mile shares are both computed and printed; counts accompany every rate.
- Direction of causality: no causal claim is made; the brief's interpretation section names the planning-cycle fill as the strongest alternative explanation for blank committed years.
- Category and definition changes: single snapshot layer, no time trend is claimed; Committed_Year spans 2017-2035 and is reported as recorded, split into past, future, and blank.
- Exact date range: snapshot pulled 2026-12-20; no analysis window applies beyond the field values as recorded.
- Match rate: no join; not applicable (see join hygiene).
- Small counts: percentages on small counts carry the underlying count; JCP RRX (rated base 15) is explicitly not used for a headline share, and street counts are printed as counts, not rates.
- Official definitions: EstimatedOCR and Committed_Year are the layer's own field names and labels, reproduced as recorded; no city standard is compared against, so no external definition is cited.

## Sync gate
README dependency list (python3, requests, matplotlib, Pillow) matches the imports in code/pull_and_build.py, code/charts.py, and code/hero_composite.py. Every number in brief-draft.md was cross-checked against stats.json after the final build (totals, OCR counts, lane-miles, Poor-or-worse counts and shares, committed-year splits, treatment counts, top streets).

## Story gate
Thesis (recorded before analysis, from the 2026-12-19 pick): what condition Denver's streets are in, and whether the schedule recorded in the same inventory covers the worst of them.
Cold reader (saw only the finished brief): point returned - "Of Denver's rated street segments, 17.2% are rated Poor or worse, and nearly a third of those lowest-rated segments have no committed treatment year recorded in the city's own inventory" - matches the thesis in substance. Most memorable number: 1,218, the no-committed-year count, which is the second half of the headline finding as printed in the one-line summary and the hero (4,156 rated Poor or worse; 1,218 of them with no committed year). Bored/lost point: the pavement-class breakdown in the Poor-or-worse section - fixed in this run by trimming that bullet to the asphalt total with the full table pointed to stats.json; no figure changed.
Human-scale conversion: about 1 in 5.8 rated segments is rated Poor or worse, labeled derived in the brief.
