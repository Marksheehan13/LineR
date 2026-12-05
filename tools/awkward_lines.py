"""Awkward lines written by hand for the classifier comparison (Deliverable 1, section 1.6).

Abbreviations, misspellings, unusual wording and unseen suppliers: the kind of line a generated training
set does not cover well. Each is (supplier, description, band to claim).

IMPORTANT: the bands follow the illustrative labels in tools/vocabulary.py (0 also covers VAT that cannot
be reclaimed). They are NOT tax advice and have not been checked by an accountant (risk R16). Check each
one against your own bookkeeping practice before you quote a result, and edit any you disagree with."""
from __future__ import annotations

from decimal import Decimal

D = Decimal

AWKWARD: list[tuple[str, str, Decimal]] = [
    # abbreviations
    ("Corrib Fuels", "ULP 95 pump 3", D("0")),
    ("Quay Street News", "IRISH TMS", D("9")),
    ("Hollow Glen Energy", "ELEC STD CHG", D("13.5")),
    ("Lee Valley Stationery", "A4 PPR 5 REAMS", D("23")),
    ("Bridge Street Cafe", "STAFF LNCH", D("0")),
    ("Harbour IT Supplies", "HDMI CBL 2M", D("23")),
    ("Dunmore Builders Merchants", "PLMBG LABR", D("13.5")),
    ("Greenfield Foods", "MLK 2L X3", D("0")),
    # misspellings
    ("Quay Street News", "newpaper daily", D("9")),
    ("Slieve Road Garage", "unlead petrl", D("0")),
    ("Rathmore Electrical", "electrican callout", D("13.5")),
    ("Brindle Business Centre", "toner cartrige", D("23")),
    ("Linden House Hotel", "hotle room 1 nite", D("0")),
    ("Harbour Cinema", "cinama tickt", D("9")),
    ("Mill Lane Supermarket", "brwn bred", D("0")),
    ("Kinsale Web Services", "domian renewl", D("23")),
    # unusual wording, same meaning as items in the vocabulary
    ("Westbridge Newsagents", "daily paper", D("9")),
    ("Atlantic Forecourt", "fill up van", D("0")),
    ("Southern Heat Oils", "home heating fill 300l", D("13.5")),
    ("Murphy Hegarty Accountants", "year end accounts prep", D("23")),
    ("The Anchor Inn", "lunch for the lads", D("0")),
    ("Riverside Leisure Centre", "10 swim passes", D("9")),
    ("Cahir Plumbing Services", "fix leaking tap", D("13.5")),
    ("Eastside Auto Parts", "new wipers", D("23")),
    # unseen suppliers (no supplier help available)
    ("Orchard Stores", "diesel", D("0")),
    ("Orchard Stores", "magazine", D("9")),
    ("Orchard Stores", "ballpoint pens", D("23")),
    ("Nugent & Sons", "boiler service", D("13.5")),
    ("Nugent & Sons", "bed and breakfast", D("0")),
    ("Nugent & Sons", "laptop charger", D("23")),
    ("", "briquettes", D("13.5")),
    ("", "museum entry", D("9")),
    # supplier that points the wrong way (a shop selling a service, a garage selling a paper)
    ("Corrib Fuels", "daily newspaper", D("9")),
    ("Corrib Fuels", "bread", D("0")),
    ("Quay Street News", "cordless drill", D("23")),
    ("Greenfield Foods", "window cleaning", D("13.5")),
    ("Harbour Cinema", "bin liners", D("23")),
    ("Bridge Street Cafe", "ink cartridge black", D("23")),
    # words that mean nothing to a model trained on the vocabulary
    ("Quay Street News", "misc", D("23")),
    ("Corrib Office Supplies", "sundries", D("23")),
]
