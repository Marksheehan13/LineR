"""The evaluation tools used for the Deliverable 3 test report: small checks that their helpers are right,
so the numbers in the report can be trusted. They do not re-run the full evaluation."""
from datetime import date
from decimal import Decimal as D

from liner.config import ALLOWED_BANDS
from liner.models import Document, Field, Line
from liner.parsing import band_key
from tools.awkward_lines import AWKWARD
from tools.evaluate_classifier import SupplierKeywordBaseline
from tools.evaluate_pipeline import figures_wrong, norm, truth_by_band

TRUTH = {"supplier": "Quay Street News", "date": "2026-08-12", "total": "20.00",
         "lines": [{"amount": "10.00", "band": "0"}, {"amount": "10.00", "band": "23"}]}


def doc(**over):
    base = dict(user_id="u", supplier=Field("Quay Street News"), date=Field(date(2026, 8, 12)),
                total=Field(D("20.00")), lines=[Line(amount=D("10.00")), Line(amount=D("10.00"))])
    base.update(over)
    return Document(**base)


def test_norm_ignores_case_and_punctuation():
    assert norm("Daly's  Corner-Shop") == norm("dalys corner shop")


def test_truth_by_band_sums_lines_per_band():
    assert truth_by_band(TRUTH) == {"0": D("10.00"), "23": D("10.00")}


def test_figures_wrong_reports_nothing_when_all_match():
    assert figures_wrong(TRUTH, doc()) == []


def test_figures_wrong_names_each_wrong_field():
    bad = doc(supplier=Field("Quay Street Mews"), date=Field(date(2026, 8, 13)), total=Field(D("21.00")),
              lines=[Line(amount=D("10.00")), Line(amount=D("11.00"))])
    assert figures_wrong(TRUTH, bad) == ["supplier", "date", "total", "line amounts"]


def test_figures_wrong_treats_a_missing_field_as_wrong():
    assert figures_wrong(TRUTH, doc(date=Field(), total=Field())) == ["date", "total"]


def test_baseline_prefers_the_suppliers_usual_band():
    base = SupplierKeywordBaseline([("Shop A", "bread", D("0")), ("Shop A", "milk", D("0")),
                                    ("Shop A", "pens", D("23"))])
    assert base.predict("Shop A", "anything at all") == "0"


def test_baseline_falls_back_to_words_then_to_the_standard_rate():
    base = SupplierKeywordBaseline([("Shop A", "diesel", D("0")), ("Shop B", "magazine", D("9"))])
    assert base.predict("Unseen Ltd", "diesel pump") == "0"
    assert base.predict("Unseen Ltd", "zzz qqq") == "23"


def test_baseline_ignores_supplier_case():
    base = SupplierKeywordBaseline([("Shop A", "bread", D("0"))])
    assert base.predict("SHOP A", "x") == "0"


def test_awkward_lines_use_allowed_bands_and_have_text():
    allowed = {band_key(b) for b in ALLOWED_BANDS}
    assert len(AWKWARD) == 40
    assert all(band_key(b) in allowed and d.strip() for _, d, b in AWKWARD)
