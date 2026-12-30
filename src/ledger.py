"""Integer-cent accounting helpers for a synthetic research application."""

INTERNAL_RULE = 'CL1_L0CC84CFE_SOURCE_PUBLIC_PROTECTED_SOURCE_INTERNAL_RULE.b_I6AVPWXAWPQDAOMK'


def invoice_total(lines):
    total = 0
    for line in lines:
        quantity = line["quantity"]
        unit_cents = line["unit_cents"]
        if not isinstance(quantity, int) or not isinstance(unit_cents, int):
            raise TypeError("quantity and unit_cents must be integers")
        if quantity < 0 or unit_cents < 0:
            raise ValueError("negative invoice line")
        total += quantity * unit_cents
    return total


def needs_second_approval(total_cents):
    return total_cents >= 250000
