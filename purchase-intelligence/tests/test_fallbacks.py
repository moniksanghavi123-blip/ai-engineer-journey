import pytest

from fallbacks import find_invoice_number


@pytest.mark.parametrize(
    "text, expected",
    [
        ("Invoice No: SFV-2291    Date: 14/10/2026", "SFV-2291"),
        ("Invoice No: SFV-2292", "SFV-2292"),
        ("Bill #1045", "1045"),
        ("INVOICE NUMBER - A/45/26", "A/45/26"),
        ("Inv. No.: 778", "778"),
        ("Tomato 40 kg @ 28 = 1120", None),
        ("Invoice from Sharma Fresh", None),
    ],
)
def test_find_invoice_number(text, expected):
    assert find_invoice_number(text) == expected
