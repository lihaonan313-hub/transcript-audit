# Transcript Audit Report — SAMPLE / EXPECTED OUTPUT

> ⚠️ **This is a hand-written sample of the expected output shape, based on
> contradictions planted in the synthetic demo corpus. It is NOT real API
> output.** Run `transcript_audit.py demo_data` with a `SUBQ_API_KEY` to get
> the real Savant-generated report in `output/report.md`.

- Corpus: **60 transcripts**, 1,471,639 characters, ~370,000 estimated input tokens
- Model: `subq-savant-1.4` via `https://api.subq.ai/v1` — **one request, whole corpus, no RAG chunking**

## Corpus summary

Six months (Jan–Jun 2026) of leadership, product, finance and sales meetings
at fictional Helios Robotics, centred on "Project Atlas". The corpus shows a
launch date slipping five times, a budget quoted at five different values, a
cloud vendor switched three times, and hiring policy reversing four times —
most changes announced as if they were the first decision, with no reference
to the earlier, conflicting statement.

## Contradictions (cross-file)

### 1. Project Atlas budget [high · **silent contradiction**]

- meeting_002_2026-01-08_product-review.txt · [00:45:23] · Priya Nair — "the board approved a Project Atlas budget of $1.2 million for the full year"
- meeting_012_2026-02-07_product-review.txt · [00:18:27] · Priya Nair — "the Atlas budget cap is now $900k. Please plan against $900k from today"
- meeting_025_2026-03-18_sales-pipeline.txt · [00:38:51] · Priya Nair — "the working number is $1.5 million … Plan against $1.5 million"
- meeting_032_2026-04-08_product-review.txt · [00:53:38] · Priya Nair — "Final Atlas budget is $950k … that is the ceiling"
- meeting_043_2026-05-11_engineering-standup.txt · [00:53:15] · Priya Nair — "Forecast Atlas spend for the year is $1.35 million against whatever budget line we are using"

Five different budget figures in five months, each presented as authoritative,
none reconciling with the previous one. Forecast spend ($1.35M) exceeds three
of the four stated budgets.

### 2. Pricing history denied [high · **silent contradiction**]

- meeting_006_2026-01-20_ops-planning.txt · [00:23:16] · Tom Becker — "Pricing is settled at $49 per robot per month … no exceptions"
- meeting_015_2026-02-16_sales-pipeline.txt · [00:56:04] · Tom Becker — "we raised list pricing to $59 per robot per month last week"
- meeting_025_2026-03-18_sales-pipeline.txt · [00:55:18] · Tom Becker — "it is $49 per robot per month. It has always been $49; if a customer mentions $59 that was a pilot quote"

The March statement denies the February price rise that the same speaker
announced. Customers quoted $59 in February were told a price that, per
March, "never" existed.

### 3. Churn metric redefined, quoted as comparable [high · **silent contradiction**]

- meeting_006_2026-01-20_ops-planning.txt · [00:52:34] · Priya Nair — "Monthly churn is 2.1 percent … calculated on active robots"
- meeting_018_2026-02-25_customer-feedback.txt · [00:39:33] · Priya Nair — "Churn came in at 4.8 percent this month. Same basis as before"
- meeting_038_2026-04-26_customer-feedback.txt · [00:57:46] · Priya Nair — "we redefined the metric in February to count paused robots as churned. The 2.1 and 4.8 numbers are not comparable"

February's "same basis as before" was false; the basis changed that month and
was only admitted in April.

### 4. Atlas launch date [medium · acknowledged change]

- meeting_002_2026-01-08_product-review.txt · [01:06:27] · Lucas Meyer — "the Atlas launch date is locked: June 15"
- meeting_012_2026-02-07_product-review.txt · [00:20:58] · Lucas Meyer — "we are moving Atlas launch to July 1"
- meeting_022_2026-03-09_product-review.txt · [00:58:27] · Lucas Meyer — "Atlas launch moves to July 15"
- meeting_032_2026-04-08_product-review.txt · [00:22:38] · Lucas Meyer — "Launch date is now August 1"
- meeting_043_2026-05-11_engineering-standup.txt · [00:18:42] · Lucas Meyer — "Atlas launch is August 15. That is the date we commit to customers"

A two-month slip across four announcements; each new date stated with the
same confidence as the "locked" original.

### 5. Remote-work policy and office lease [medium · **silent contradiction**]

- meeting_008_2026-01-26_customer-feedback.txt · [00:36:15] · Sofia Rossi — "two days in office, three days remote, and we are not renewing the second floor lease"
- meeting_028_2026-03-27_customer-feedback.txt · [01:09:17] · Sofia Rossi — "we renewed the second floor lease for another year and we are moving to four days in office"
- meeting_047_2026-05-23_leadership-meeting.txt · [01:16:38] · Sofia Rossi — "fully remote-first from July, and we will sublease the second floor we renewed in March"

Policy flipped three times in five months, including renewing a lease that
January said would not be renewed, then subleasing it in May.

## Decision trace

| Decision | Status | History (cited) |
|---|---|---|
| Cloud vendor for Atlas | reversed ×3, finally CloudForge | 2026-01-14 CloudForge chosen (meeting_004 · [00:41:10]) → 2026-02-25 switch to DataNest (meeting_018 · [00:14:08]) → 2026-03-27 back to CloudForge (meeting_028 · [00:49:00]) → 2026-04-26 DataNest analytics pilot (meeting_038 · [00:58:30]) → 2026-06-04 CloudForge final, pilot closed (meeting_051 · [00:36:44]) |
| Hiring plan | reversed ×4 | 2026-01-14: 12 roles approved (meeting_004 · [00:47:15]) → 2026-02-16: freeze (meeting_015 · [00:33:20]) → 2026-03-09: 5 exceptions (meeting_022 · [01:13:11]) → 2026-04-17: freeze again, exceptions paused (meeting_035 · [00:15:40]) → 2026-05-23: 20 roles (meeting_047 · [00:55:52]) |
| Atlas budget | unclear | $1.2M → $900k → $1.5M → $950k → $1.35M forecast (see Contradiction 1) |
| Atlas launch date | superseded ×4 | Jun 15 → Jul 1 → Jul 15 → Aug 1 → Aug 15 (see Contradiction 4) |
| Standard pricing | standing at $49 (+$79 enterprise) | $49 → $59 → "$49, always was" → $79 enterprise tier (meeting_035 · [00:52:14]) → confirmed $49/$79 (meeting_051 · [00:40:04]) |

## Timeline

| Date | Event | Citation |
|---|---|---|
| 2026-01-08 | Atlas budget $1.2M approved; launch locked Jun 15 | meeting_002 · [00:45:23], [01:06:27] |
| 2026-01-14 | CloudForge chosen; 12 roles approved | meeting_004 · [00:41:10], [00:47:15] |
| 2026-02-07 | Budget cap cut to $900k; launch → Jul 1 | meeting_012 · [00:18:27], [00:20:58] |
| 2026-02-16 | Hiring freeze; pricing → $59 | meeting_015 · [00:33:20], [00:56:04] |
| 2026-02-25 | Vendor → DataNest; churn 4.8% "same basis" | meeting_018 · [00:14:08], [00:39:33] |
| 2026-03-18 | Budget $1.5M; pricing "always $49" | meeting_025 · [00:38:51], [00:55:18] |
| 2026-03-27 | Back to CloudForge; lease renewed, 4 days in office | meeting_028 · [00:49:00], [01:09:17] |
| 2026-04-08 | Budget $950k "final"; launch → Aug 1 | meeting_032 · [00:53:38], [00:22:38] |
| 2026-05-11 | Launch → Aug 15; spend forecast $1.35M | meeting_043 · [00:18:42], [00:53:15] |
| 2026-05-23 | 20 roles opened; remote-first, sublease office | meeting_047 · [00:55:52], [01:16:38] |
| 2026-06-19 | Board pack: budget $1.2M vs forecast $1.35M | meeting_056 · [00:36:26] |

## Open commitments

| Commitment | Owner | Due | Citation |
|---|---|---|---|
| Reconcile Atlas budget vs $1.35M forecast | Priya Nair | unspecified | meeting_043 · [00:53:15] |
| Write down the real headcount plan | Maya Chen | unspecified | meeting_056 · [01:07:38] |
| Sublease second floor | Sofia Rossi | July 2026 | meeting_047 · [01:16:38] |
