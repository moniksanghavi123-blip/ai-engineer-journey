import re

# "Invoice No: SFV-2291", "Bill #123", "Inv. No.: 778", "Invoice Number - A/45" ...
INVOICE_NUMBER_PATTERN = re.compile(
    r"(?:invoice|bill|inv)\.?\s*(?:no\.?|number|num|#)\s*[:.\-]?\s*([A-Za-z0-9][A-Za-z0-9\-/]*)",
    re.IGNORECASE,
)


def find_invoice_number(text: str) -> str | None:
    """Look for a labelled invoice number in the raw text. None if not found."""
    match = INVOICE_NUMBER_PATTERN.search(text)
    return match.group(1) if match else None
