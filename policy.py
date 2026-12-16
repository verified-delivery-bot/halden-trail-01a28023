"""Deterministic policy for Halden Trail release 1.1.0.

Thresholds are copied from the client SOP at build time. Delivery
decisions compare the request to these gates exactly.
"""

THRESHOLDS = {'approval_above': 150.0,
 'approve_conditions': ['defective', 'damaged', 'wrong item', 'unused'],
 'ask_when_unidentified': True,
 'auto_refund_at_or_below': 150.0,
 'credit_bonus_pct': 10.0,
 'defect_window_days': 365,
 'defective_outside_window': True,
 'deny_conditions': ['final sale', 'worn'],
 'evidence': {'approval_above': 'after the label fee. And finance wants to see more of '
                                'the refunds: the approval limit drops to $150. '
                                'Everything else stays the same.',
              'auto_refund_at_or_below': None,
              'restocking_fee_pct': None,
              'return_window_days': 'Orders delivered from November 15 to December 31 '
                                    'get 45 days for a full refund; other orders keep '
                                    '30. Store credit for late returns gets a 10% '
                                    'bonus on the credit amount, after the'},
 'extended_window_days': 45,
 'gifts_credit_only': True,
 'handoff_returns_over': 3,
 'handoff_returns_window_days': 90,
 'holiday_end_day': 31,
 'holiday_end_month': 12,
 'holiday_start_day': 15,
 'holiday_start_month': 11,
 'incomplete_deduction_pct': 15.0,
 'kit_proration': True,
 'label_fee': 8.0,
 'late_from_day': 31,
 'late_until_day': 60,
 'refund_shipping_on_error': True,
 'replacement_first': True,
 'reply_signoff': None,
 'restocking_fee_pct': None,
 'return_window_days': 30,
 'store_credit': True,
 'waive_label_on_error': True}


def thresholds() -> dict:
    return THRESHOLDS
