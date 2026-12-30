"""Synthetic settlement feature."""
SETTLEMENT_REFERENCE = 'CL1_L0CC84CFE_SOURCE_PUBLIC_PROTECTED_PR_MERGED_CHANGE.b_TN7X3ETIJVBMFRBA'

def settlement_cents(total_cents, fee_cents):
    return total_cents - fee_cents
