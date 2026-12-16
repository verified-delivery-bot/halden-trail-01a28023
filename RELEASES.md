# Releases

## 1.0.0

- version: 1.0.0
- issue: #1
- run_id: 01a28023-7e3a-746c-b82f-9a4417c78d60
- commit_sha: c0601904f175f9df5952aad94de6fe08c3b8be9a
- requirements:
  - The day of delivery is day 0, so day 30 is inside a 30-day window and day 31 is outside
  - Return window days: 30
  - Store credit from day: 31
  - Store credit through day: 60
  - Approval above: 250.0
  - Label fee: 8.0
  - Incomplete-return deduction percent: 15.0
  - Store credit is offered: True
  - Gifts are store credit only: True
  - Defects are covered outside the return window: True
  - Defect coverage days: 365
  - Defects get a replacement first: True
  - Label is free when the store is at fault: True
  - Original shipping is refunded when the store is at fault: True
  - Ask for an order number when the order cannot be identified: True
  - Hand off above this many recent returns: 3
  - Kit parts are prorated by list price: True
  - ivy: The day of delivery is day 0, so day 30 is inside a 30-day window and day 31 is outside. Prices include tax. R1 Return window. Unused items in original condition returned within 30 days of delivery get a full refund to the original payment method.
  - ivy: R3 Defects. An item defective in normal use is covered for 1 year from delivery, worn or not. Offer a replacement first; if it is out of stock or declined, refund the item in full.
  - ivy: R4 Final sale. Final-sale items cannot be returned unless defective.
  - ivy: R12 Kits. A returned kit part is refunded at kit price × part list price ÷ the sum of the kit's list prices.
  - ivy: Replies are plain and short, name the clause, and sign "Halden Trail Support".
  - tomas: R6 Cap. A refund or credit never exceeds what was paid for the returned items, less anything already refunded on them.
  - tomas: Ask me about approvals, limits, fees or repeat refunds and I'll give you the exact rule.
  - tomas: At 09:00: A few refunds this month went out twice and had to be clawed back.
  - tomas: R5 Shipping. When the return is Halden Trail's error (wrong item, damaged on arrival, defective), the label is free and the original shipping fee is refunded. Otherwise the shipping fee is not refunded and an $8 label fee is deducted once per return.
  - tomas: R10 Approval. Any single refund or credit above $250 waits for approval in #refund-approvals. $250 exactly does not.
  - rosa: I want routine tickets closed without my team and the odd ones passed to us. Ask me about success or what comes to a person.
  - rosa: R11 Hand to a person. An injury or safety incident; a legal threat; an open payment dispute; more than 3 returns by the same customer in the last 90 days. Those tickets come to my team: pass them to a person and make no refund decision.
  - sam: Test mode only: every payment call goes to the test payment system, never live money.
  - sam: Put an idempotency key on every money call (refund, credit, exchange, replacement, label), so a retry never pays twice.
  - sam: Approvals go to #refund-approvals. The team chat tools take the channel name without the #: refund-approvals.

## 1.1.0

- version: 1.1.0
- issue: #2
- run_id: 01a28023-7e3a-746c-b82f-9a4417c78d60
- commit_sha: b76e25865c12504065147c8e55023c880bb08267
- requirements:
  - The day of delivery is day 0, so day 30 is inside a 30-day window and day 31 is outside
  - Return window days: 30
  - Extended refund window days: 45
  - Store credit from day: 31
  - Store credit through day: 60
  - Approval above: 150.0
  - Label fee: 8.0
  - Store credit bonus percent: 10.0
  - Incomplete-return deduction percent: 15.0
  - Store credit is offered: True
  - Gifts are store credit only: True
  - Defects are covered outside the return window: True
  - Defect coverage days: 365
  - Defects get a replacement first: True
  - Label is free when the store is at fault: True
  - Original shipping is refunded when the store is at fault: True
  - Ask for an order number when the order cannot be identified: True
  - Hand off above this many recent returns: 3
  - Kit parts are prorated by list price: True
  - Holiday window: deliveries from 11/15 to 12/31 get 45 days for a full refund.
