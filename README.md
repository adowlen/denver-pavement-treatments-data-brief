# Denver Pavement Treatments and Condition - Machine Readable

Denver street pavement condition and committed treatment years, from the city's ASSET_PAVEMENT_L inventory.

Headline: 4,156 of 24,209 rated segments are rated Poor, Very Poor, or Failed (17.2%, derived); 1,218 of those 4,156 carry no committed treatment year.

## Contents
- brief-draft.md - the brief
- charts/ - chart_ocr_distribution.png, chart_poor_committed.png
- hero.png - headline graphic
- stats.json - every figure in the brief
- data/ - pavement_segments.csv (fields used in the brief; full pull in code/pull_and_build.py), audit_output.txt
- code/ - pull_and_build.py, charts.py, hero_composite.py
- sources.md, verification.md, reviewer-notes.md, social-drafts.md

## Dependencies
python3, requests, matplotlib, Pillow

## Reuse and citation
Licensed CC BY 4.0 (see LICENSE). Please cite: Machine Readable, "Denver Pavement Treatments and Condition" (2026-12-20), https://github.com/adowlen/denver-pavement-treatments-data-brief

Part of Machine Readable: https://adowlen.github.io/machine-readable/
