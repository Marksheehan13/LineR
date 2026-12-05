Classifier comparison (both trained on the same 2,000 synthetic lines)

| Test set | Lines | Naive Bayes (the app) | Supplier + keyword baseline |
|---|---|---|---|
| Generated, fresh seed (flatters both) | 387 | 364 (94.1%) | 271 (70.0%) |
| Hand-written awkward lines | 40 | 34 (85.0%) | 31 (77.5%) |

Awkward lines by kind (correct / lines):

| Kind | Naive Bayes | Baseline |
|---|---|---|
| abbreviations | 8/8 | 7/8 |
| misspellings | 6/8 | 7/8 |
| unusual wording | 7/8 | 7/8 |
| unseen supplier | 8/8 | 8/8 |
| supplier points the wrong way | 4/6 | 1/6 |
| meaningless words | 1/2 | 1/2 |

Does the confidence score warn the user? (Naive Bayes, both test sets together)

| Confidence | Lines | Correct |
|---|---|---|
| 90% and over | 368 | 360 (98%) |
| 70% to 90% | 36 | 29 (81%) |
| under 70% (flagged low) | 23 | 9 (39%) |

Naive Bayes confusion matrix, generated lines (rows true, columns predicted):

| True \ predicted | 23 | 13.5 | 9 | 0 |
|---|---|---|---|---|
| 23% | 152 | 9 | 2 | 2 |
| 13.5% | 1 | 65 | 1 | 1 |
| 9% | 0 | 2 | 42 | 0 |
| 0% | 0 | 4 | 1 | 105 |

Awkward lines Naive Bayes got wrong (supplier / description / true / predicted / confidence):

- Quay Street News / newpaper daily / 9% / 0% / 75%
- Mill Lane Supermarket / brwn bred / 0% / 9% / 58%
- Westbridge Newsagents / daily paper / 9% / 23% / 86%
- Corrib Fuels / daily newspaper / 9% / 0% / 50%
- Harbour Cinema / bin liners / 23% / 9% / 52%
- Quay Street News / misc / 23% / 0% / 75%
