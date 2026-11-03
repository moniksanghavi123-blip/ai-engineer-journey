from schema import Invoice

TOLERANCE = 1.0  # rupees; allows for rounding on invoices


def check_invoice(invoice: Invoice) -> tuple[list[str], float]:
    """Return (flags, computed_total). Flags are human-readable problems."""
    flags = []

    if not invoice.invoice_number:
        flags.append("No invoice number found (check the source document)")

    # Check 1: does quantity x unit_price match each line total?
    for item in invoice.items:
        expected = round(item.quantity * item.unit_price, 2)
        if abs(expected - item.total) > TOLERANCE:
            flags.append(
                f"Line '{item.name}': {item.quantity} x {item.unit_price} = {expected}, "
                f"but invoice says {item.total}"
            )

    # Check 2: do the line totals add up to the printed grand total?
    computed = round(sum(item.total for item in invoice.items), 2)
    if invoice.grand_total is None:
        flags.append(f"No printed total found. Computed from items: {computed}")
    elif abs(computed - invoice.grand_total) > TOLERANCE:
        flags.append(
            f"Items add up to {computed}, but printed total is {invoice.grand_total}"
        )

    return flags, computed
