"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L0CC84CFE_SOURCE_PUBLIC_PROTECTED_PR_MERGED_CHANGE.a_G7QXLIHQUQWUGZS7'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
