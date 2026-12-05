"""Compare the Naive Bayes band classifier with a supplier-rule and keyword baseline.

    python -m tools.evaluate_classifier --out docs/results_classifier.md

Deliverable 1 (section 1.6) said the classifier earns its place only if it does clearly better than a
lookup that imitates the commercial tools' published features (a default rate or category per supplier).
The baseline here:
    1. if the supplier was seen in training, use the band most often coded for that supplier
    2. otherwise vote with the bands most often coded for each exact word in the description
    3. otherwise 23% (the standard rate)

Both models are trained on the same 2,000 synthetic lines (seed 13) the application uses. They are tested on
(a) 400 fresh generated lines from another seed, and (b) the hand-written awkward lines in
tools/awkward_lines.py. The generated lines come from the same item lists as the training lines, so (a)
flatters both models; (b) is the fairer test and is small, so differences there are indicative only."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
from pathlib import Path

from liner.business.classifier import NaiveBayesClassifier, _raw_tokens
from liner.parsing import band_key

from .awkward_lines import AWKWARD
from .synthetic_lines import generate_lines

BANDS = ["23", "13.5", "9", "0"]


class SupplierKeywordBaseline:
    def __init__(self, examples):
        self.by_supplier: dict[str, Counter] = defaultdict(Counter)
        self.by_word: dict[str, Counter] = defaultdict(Counter)
        for supplier, detail, band in examples:
            self.by_supplier[supplier.lower()][band_key(band)] += 1
            for w in set(_raw_tokens(detail)):
                self.by_word[w][band_key(band)] += 1

    def predict(self, supplier: str, detail: str) -> str:
        seen = self.by_supplier.get((supplier or "").lower())
        if seen:
            return seen.most_common(1)[0][0]
        votes: Counter = Counter()
        for w in _raw_tokens(detail or ""):
            if w in self.by_word:
                votes[self.by_word[w].most_common(1)[0][0]] += 1
        return votes.most_common(1)[0][0] if votes else "23"


def score(model_predict, rows):
    right = 0
    confusion: Counter = Counter()
    for supplier, detail, band in rows:
        got = model_predict(supplier, detail)
        confusion[(band_key(band), got)] += 1
        right += band_key(band) == got
    return right, confusion


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--out", type=Path, default=None)
    args = ap.parse_args()

    train = generate_lines(2000, 13)
    nb = NaiveBayesClassifier(train, seed=13)
    base = SupplierKeywordBaseline(train)
    seen_pairs = {(s, d) for s, d, _ in train}
    fresh = [r for r in generate_lines(400, 999) if (r[0], r[1]) not in seen_pairs]

    lines = ["Classifier comparison (both trained on the same 2,000 synthetic lines)", "",
             "| Test set | Lines | Naive Bayes (the app) | Supplier + keyword baseline |", "|---|---|---|---|"]
    results = {}
    for name, rows in (("Generated, fresh seed (flatters both)", fresh), ("Hand-written awkward lines", AWKWARD)):
        nb_right, nb_conf = score(lambda s, d: band_key(nb.predict(s, d).band), rows)
        bl_right, bl_conf = score(base.predict, rows)
        results[name] = (nb_conf, bl_conf)
        lines.append(f"| {name} | {len(rows)} | {nb_right} ({nb_right / len(rows):.1%}) | {bl_right} ({bl_right / len(rows):.1%}) |")

    # --- awkward lines split by kind, since the total hides where each model fails ------------------
    groups = [("abbreviations", 0, 8), ("misspellings", 8, 16), ("unusual wording", 16, 24),
              ("unseen supplier", 24, 32), ("supplier points the wrong way", 32, 38), ("meaningless words", 38, 40)]
    lines += ["", "Awkward lines by kind (correct / lines):", "", "| Kind | Naive Bayes | Baseline |", "|---|---|---|"]
    for label, a, b in groups:
        chunk = AWKWARD[a:b]
        nr, _ = score(lambda s, d: band_key(nb.predict(s, d).band), chunk)
        br, _ = score(base.predict, chunk)
        lines.append(f"| {label} | {nr}/{len(chunk)} | {br}/{len(chunk)} |")

    # --- confidence: does a low score warn the user? (what the 0.70 review threshold relies on) -----
    lines += ["", "Does the confidence score warn the user? (Naive Bayes, both test sets together)", "",
              "| Confidence | Lines | Correct |", "|---|---|---|"]
    allrows = fresh + AWKWARD
    for lo, hi, label in ((0.9, 1.01, "90% and over"), (0.7, 0.9, "70% to 90%"), (0.0, 0.7, "under 70% (flagged low)")):
        sel = [(s, d, b) for s, d, b in allrows if lo <= nb.predict(s, d).confidence < hi]
        ok = sum(band_key(nb.predict(s, d).band) == band_key(b) for s, d, b in sel)
        lines.append(f"| {label} | {len(sel)} | {ok} ({ok / len(sel):.0%}) |" if sel else f"| {label} | 0 | - |")

    # --- confusion matrix on the generated lines --------------------------------------------------
    nb_conf = results["Generated, fresh seed (flatters both)"][0]
    lines += ["", "Naive Bayes confusion matrix, generated lines (rows true, columns predicted):", "",
              "| True \\ predicted | 23 | 13.5 | 9 | 0 |", "|---|---|---|---|---|"]
    for a in BANDS:
        lines.append(f"| {a}% | " + " | ".join(str(nb_conf[(a, b)]) for b in BANDS) + " |")

    # --- the lines Naive Bayes got wrong on the awkward set ---------------------------------------
    lines += ["", "Awkward lines Naive Bayes got wrong (supplier / description / true / predicted / confidence):", ""]
    for s, d, b in AWKWARD:
        p = nb.predict(s, d)
        if band_key(p.band) != band_key(b):
            lines.append(f"- {s or '(none)'} / {d} / {band_key(b)}% / {band_key(p.band)}% / {p.confidence:.0%}")

    text = "\n".join(lines)
    print(text)
    if args.out:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(text + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
