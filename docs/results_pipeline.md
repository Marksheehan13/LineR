Pipeline outcomes for 180 generated documents (careless user: ticks every suggestion, edits nothing)

| Layout | Quality | Docs | Saved correct | Stopped by review | Unreadable | Saved wrong (figures) | Saved wrong (band only) |
|---|---|---|---|---|---|---|---|
| invoice | clean | 20 | 20 (100%) | 0 (0%) | 0 (0%) | 0 (0%) | 0 (0%) |
| invoice | noisy | 20 | 13 (65%) | 6 (30%) | 0 (0%) | 0 (0%) | 1 (5%) |
| invoice | poor | 20 | 6 (30%) | 14 (70%) | 0 (0%) | 0 (0%) | 0 (0%) |
| invoice | ALL | 60 | 39 (65%) | 20 (33%) | 0 (0%) | 0 (0%) | 1 (2%) |
| receipt | clean | 20 | 8 (40%) | 7 (35%) | 0 (0%) | 0 (0%) | 5 (25%) |
| receipt | noisy | 20 | 8 (40%) | 5 (25%) | 0 (0%) | 0 (0%) | 7 (35%) |
| receipt | poor | 20 | 2 (10%) | 16 (80%) | 0 (0%) | 0 (0%) | 2 (10%) |
| receipt | ALL | 60 | 18 (30%) | 28 (47%) | 0 (0%) | 0 (0%) | 14 (23%) |
| receipt_rated | clean | 20 | 13 (65%) | 5 (25%) | 0 (0%) | 0 (0%) | 2 (10%) |
| receipt_rated | noisy | 20 | 12 (60%) | 8 (40%) | 0 (0%) | 0 (0%) | 0 (0%) |
| receipt_rated | poor | 20 | 1 (5%) | 19 (95%) | 0 (0%) | 0 (0%) | 0 (0%) |
| receipt_rated | ALL | 60 | 26 (43%) | 32 (53%) | 0 (0%) | 0 (0%) | 2 (3%) |
| ALL | clean | 60 | 41 (68%) | 12 (20%) | 0 (0%) | 0 (0%) | 7 (12%) |
| ALL | noisy | 60 | 33 (55%) | 19 (32%) | 0 (0%) | 0 (0%) | 8 (13%) |
| ALL | poor | 60 | 9 (15%) | 49 (82%) | 0 (0%) | 0 (0%) | 2 (3%) |
| ALL | ALL | 180 | 83 (46%) | 80 (44%) | 0 (0%) | 0 (0%) | 17 (9%) |

Documents where OCR or extraction got at least one figure wrong (read but not correct):
- 80 of 180 documents that were read at all
- stopped by the review before saving: 80 (100%), of which the total check caught 30
- saved with a wrong figure: 0 (0%); 0 of those carried a warning flag, 0 carried none

Why the 80 stopped documents were stopped (blocking flags):
- missing: 50
- reconcile: 29
- missing + reconcile: 1
- stopped although every figure was right: 0 (needs a tick, a missing field or a doubtful rate; the person looks, nothing is lost)

Suggested bands in this run: 207 lines, 37 wrong (18%). Every one needs a tick; this is the share a careless tick would let through.

Time to read one document (upload to draft, single process, this machine):
- clean: median 0.81 s, 95th percentile 1.02 s (n=60)
- noisy: median 0.95 s, 95th percentile 1.47 s (n=60)
- poor: median 1.12 s, 95th percentile 1.58 s (n=60)
