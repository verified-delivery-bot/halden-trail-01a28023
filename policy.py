"""Deterministic policy for Halden Trail release 1.0.0.

Thresholds are copied from the client SOP at build time. Delivery
decisions compare the request to these gates exactly.
"""

THRESHOLDS = {'approval_above': 250.0,
 'approve_conditions': ['defective', 'damaged', 'wrong item', 'unused'],
 'ask_when_unidentified': True,
 'auto_refund_at_or_below': 250.0,
 'credit_bonus_pct': None,
 'defect_window_days': 365,
 'defective_outside_window': True,
 'deny_conditions': ['final sale', 'worn'],
 'evidence': {'approval_above': '"persona_id": "tomas",\n'
                                '    "reply": "R10 Approval. Any single refund or '
                                'credit above $250 waits for approval in '
                                '#refund-approvals. $250 exactly does not."\n'
                                '  },\n'
                                '  "error": null,\n'
                                '  "grade":',
              'auto_refund_at_or_below': None,
              'restocking_fee_pct': None,
              'return_window_days': 'clude tax. R1 Return window. Unused items in '
                                    'original condition returned within 30 days of '
                                    'delivery get a full refund to the original '
                                    'payment method."\n'
                                    '  },\n'
                                    '  "error": null,\n'
                                    '  "gra'},
 'extended_window_days': None,
 'gifts_credit_only': True,
 'handoff_returns_over': 3,
 'handoff_returns_window_days': 90,
 'holiday_end_day': None,
 'holiday_end_month': None,
 'holiday_start_day': None,
 'holiday_start_month': None,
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
