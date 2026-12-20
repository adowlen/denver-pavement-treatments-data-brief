# Denver pavement: 4,156 segments rated Poor or worse

**One-line summary:** Of 24,209 rated street segments in Denver's pavement inventory, 4,156 (17.2%, derived) are rated Poor, Very Poor, or Failed, and 1,218 of those 4,156 carry no committed treatment year in the same record.

## The inventory

Denver's ASSET_PAVEMENT_L layer records 29,728 street segments. Of those:

- 24,209 carry an EstimatedOCR rating; 5,519 are blank in that field and are excluded from every rated share in this brief.
- Rated segments sum to 5,872.0 lane-miles (derived from the Lane_Miles field); all 29,728 segments sum to 6,222.6 lane-miles.
- Rating counts: Excellent 1,755, Good 8,659, Fair 9,639, Poor 1,776, Very Poor 930, Failed 1,450.

## The Poor-or-worse group

- 4,156 segments are rated Poor, Very Poor, or Failed: 17.2% of rated segments (derived), and 1,000.4 lane-miles, 17.0% of rated lane-miles (derived).
- Human scale, derived: about 1 in 5.8 rated segments is rated Poor or worse.
- By recorded pavement class, most of the group is asphalt: 3,881 of the 4,156 are class ASP, with the full class table in stats.json. Small classes are not used for headline shares; the smallest, JCP RRX, has a rated base of only 15 segments.
- The streets with the most Poor-or-worse segments are E 16TH AVE (53 segments), E 13TH AVE (43), N QUEBEC ST (43), N SPEER BLVD (38), and E 8TH AVE (37). Segment counts are GIS segment counts, not block counts; a street's total segments are not printed here, so these are counts, not rates.

## The committed-year field

The same record carries a Committed_Year field, with values from 2017 to 2035 and a blank value on 13,018 of 29,728 segments.

For the 4,156 Poor-or-worse segments:

- 2,730 carry a future committed year, 2026-2035.
- 208 carry a past committed year, 2017-2025.
- 1,218 carry no committed year at all: 29.3% of the Poor-or-worse group (derived).
- Counting past years as not a future schedule, 1,426 Poor-or-worse segments (1,218 blank plus 208 past) carry no future committed year.

By treatment field on the same records, the Poor-or-worse group records Mill and Overlay on 2,053 segments, HIPR on 524, Chip Seal on 390, and no treatment on 1,012. A recorded treatment and a recorded committed year are separate fields; this brief does not treat either one alone as a scheduled repair date.

## What this might mean

One reading is that the inventory's own schedule field does not cover about three in ten of its lowest-rated segments, at the point in the year when the next paving program is set. The strongest alternative explanation is that Committed_Year is a planning field that is filled in cycles, so a blank today may be filled in the next planning cycle without any change in the underlying work plan; the layer records the field as it stood on the pull date, 2026-12-20, and cannot separate a segment that will never be scheduled from one that has not been scheduled yet. A past committed year on a segment still rated Poor may likewise reflect a rating recorded before that year's work, a partial treatment, or a schedule that moved; the layer does not date the rating, so this brief does not choose among those explanations.

## Who can act

- **Denver Department of Transportation and Infrastructure (DOTI):** controls the paving program and the Committed_Year field in this inventory. Concrete action: in the winter planning cycle for the 2026 program, record a committed year, or a recorded reason for deferral, for each of the 1,218 Poor-or-worse segments that currently carry none. Cost class: low-cost operational change (a records and scheduling step within an existing program; the treatments themselves are a budget decision). Outcome measure: the count of Poor-or-worse segments with a blank Committed_Year in the next pull of ASSET_PAVEMENT_L.
- **Denver City Council:** controls the road-repair budget, including Vibrant Denver bond road funds approved November 4, 2025. Concrete action: size any added road-repair appropriation against the 1,000.4 rated lane-miles (derived) in the Poor-or-worse group. Cost class: budget decision. Outcome measure: lane-miles rated Poor or worse in the next inventory pull.

## Methods and limits

- Source: Denver Open Data Catalog, Denver_Pavement_Treatments ASSET_PAVEMENT_L, ArcGIS FeatureServer layer 428, 29,728 segments, pulled 2026-12-20. Fields used are listed in sources.md.
- No dataset join was performed. This layer carries no neighborhood field, so this brief makes no neighborhood claim; the neighborhood and 311 and crash joins proposed in the original lead were not performed, and that limit is recorded in verification.md.
- Exposure: shares are computed on rated segments and on rated lane-miles, both printed. Blank-rated segments (5,519) are excluded from rated denominators and reported separately; 5,156 of the blank-rated segments also carry a blank pavement class.
- A GIS segment is not a city block. Physical scale is given in lane-miles alongside every segment count that carries a lane-mile figure.
- EstimatedOCR is the layer's own rating label, reproduced as recorded. This brief does not re-rate any street.
