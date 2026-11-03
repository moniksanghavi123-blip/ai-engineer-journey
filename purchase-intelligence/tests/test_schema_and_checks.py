import pytest
from pydantic import ValidationError

from checks import check_invoice
from schema import Invoice, LineItem


def make_invoice(date="14/10/2026", items=None, grand_total=6140.0):
    items = items or [
        LineItem(name="Tomato", quantity=40, unit="kg", unit_price=28, total=1120),
        LineItem(name="Onion", quantity=60, unit="kg", unit_price=32, total=1920),
        LineItem(name="Paneer", quantity=10, unit="kg", unit_price=310, total=3100),
    ]
    return Invoice(vendor="Sharma", date=date, items=items, grand_total=grand_total)


@pytest.mark.parametrize(
    "raw, expected",
    [
        ("14/10/2026", "2026-10-14"),
        ("14th Oct 26", "2026-10-14"),
        ("14-10-2026", "2026-10-14"),
        ("2026-10-14", "2026-10-14"),
        ("3/4/2026", "2026-04-03"),  # DD/MM: 3 April, not March 4
    ],
)
def test_dates_are_normalised(raw, expected):
    assert make_invoice(date=raw).date == expected


def test_garbage_date_is_rejected():
    with pytest.raises(ValidationError):
        make_invoice(date="banana")


def test_consistent_invoice_has_no_flags():
    flags, computed = check_invoice(make_invoice())
    assert flags == []
    assert computed == 6140.0


def test_wrong_line_total_is_flagged():
    items = [LineItem(name="Onion", quantity=60, unit="kg", unit_price=32, total=1950)]
    flags, _ = check_invoice(make_invoice(items=items, grand_total=1950))
    assert any("Onion" in f for f in flags)


def test_total_mismatch_is_flagged():
    flags, _ = check_invoice(make_invoice(grand_total=6500))
    assert any("printed total" in f for f in flags)


def test_missing_total_is_flagged_not_invented():
    invoice = make_invoice(grand_total=None)
    assert invoice.grand_total is None
    flags, computed = check_invoice(invoice)
    assert computed == 6140.0
    assert any("No printed total" in f for f in flags)
