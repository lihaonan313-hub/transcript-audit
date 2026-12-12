# Transcript Audit Report

- Corpus: **300 transcripts**, 7,365,030 characters, ~1,850,445 estimated input tokens
- Model: `subq-savant-1.4` via `https://api.subq.ai/v1` — **one request, whole corpus, no RAG chunking**

## Corpus summary

300 Helios Robotics meeting transcripts in chronological order, spanning 2026-01-05 to 2028-06-20: weekly syncs, product/finance/ops reviews, sales pipeline, customer feedback and leadership meetings. Most of the text is routine status filler (pilot-site run counts, regression counts, operator interviews, procurement lead times) whose numbers are internally noisy and not decision-bearing. The durable cross-document facts cluster in the first ~56 meetings (January-June 2026): the Atlas budget, Atlas launch date, cloud vendor, robot pricing, hiring headcount, office/remote policy and the churn metric; after mid-2026 the corpus records no further substantive decisions on these threads.

## Contradictions (cross-file)

### 1. Atlas program budget [high · **silent contradiction**]

- meeting_002_2026-01-08_product-review.txt · [00:45:23] · Priya Nair — "the board approved a Project Atlas budget of $1.2 million for the full year. That is the number we plan against."
- meeting_012_2026-02-07_product-review.txt · [00:18:27] · Priya Nair — "the Atlas budget cap is now $900k."
- meeting_025_2026-03-18_sales-pipeline.txt · [00:38:51] · Priya Nair — "the working number is $1.5 million now that the hardware revision is included."
- meeting_032_2026-04-08_product-review.txt · [00:53:38] · Priya Nair — "Final Atlas budget is $950k."
- meeting_056_2026-06-19_ops-planning.txt · [00:36:26] · Priya Nair — "Atlas budget $1.2 million as originally approved, forecast spend $1.35 million, launch August 15."

Five different Atlas ceilings ($1.2M, $900k, $1.5M, $950k, then a $1.35M forecast) are each stated as authoritative over five months with no reconciliation of the previous figure. The June board pack silently restates $1.2M as 'originally approved' while planning to $1.35M, so teams cannot tell which cap governs spend.

### 2. Atlas launch date [high · acknowledged change]

- meeting_002_2026-01-08_product-review.txt · [01:06:27] · Lucas Meyer — "the Atlas launch date is locked: June 15."
- meeting_012_2026-02-07_product-review.txt · [00:20:58] · Lucas Meyer — "we are moving Atlas launch to July 1."
- meeting_022_2026-03-09_product-review.txt · [00:58:27] · Lucas Meyer — "Atlas launch moves to July 15."
- meeting_032_2026-04-08_product-review.txt · [00:22:38] · Lucas Meyer — "Launch date is now August 1."
- meeting_043_2026-05-11_engineering-standup.txt · [00:18:42] · Lucas Meyer — "Atlas launch is August 15. That is the date we commit to customers from today."

The date was declared 'locked' at June 15, then slipped to July 1, July 15, August 1 and finally August 15, a 60-day slip. Each move was announced with a reason (hardening, certification, hardware revision), but the 'locked' commitment was repeatedly falsified and marketing was said to be building around June 15.

### 3. Cloud hosting vendor for Atlas [high · acknowledged change]

- meeting_004_2026-01-14_finance-review.txt · [00:41:10] · Daniel Okafor — "our cloud vendor for Atlas is CloudForge."
- meeting_018_2026-02-25_customer-feedback.txt · [00:14:08] · Daniel Okafor — "we are switching from CloudForge to DataNest for Atlas hosting."
- meeting_028_2026-03-27_customer-feedback.txt · [00:49:00] · Daniel Okafor — "We are back on CloudForge."
- meeting_038_2026-04-26_customer-feedback.txt · [00:58:30] · Daniel Okafor — "We are running a DataNest pilot for the analytics workload in parallel with CloudForge."
- meeting_051_2026-06-04_weekly-sync.txt · [00:36:44] · Daniel Okafor — "Final vendor decision: CloudForge for everything, including analytics. The DataNest pilot is closed."

Atlas hosting went CloudForge -> DataNest -> CloudForge -> parallel DataNest pilot -> CloudForge again. Every change was announced, but the final answer equals the original one, so the migration and pilot effort in between was pure churn.

### 4. Robot list pricing [high · **silent contradiction**]

- meeting_006_2026-01-20_ops-planning.txt · [00:23:16] · Tom Becker — "Pricing is settled at $49 per robot per month."
- meeting_015_2026-02-16_sales-pipeline.txt · [00:56:04] · Tom Becker — "we raised list pricing to $59 per robot per month last week."
- meeting_025_2026-03-18_sales-pipeline.txt · [00:55:18] · Tom Becker — "It has always been $49; if a customer mentions $59 that was a pilot quote."
- meeting_035_2026-04-17_sales-pipeline.txt · [00:52:14] · Tom Becker — "Enterprise pricing tier launches at $79 per robot per month."
- meeting_051_2026-06-04_weekly-sync.txt · [00:40:04] · Tom Becker — "Pricing summary for the board: standard $49, enterprise $79. The $59 experiment is done."

$49 was declared settled with 'no exceptions', then list price was raised to $59, then a later meeting asserted it 'has always been $49' and dismissed $59 as a pilot quote. That is a denial of an earlier change rather than a correction. An enterprise tier at $79 was later added and the $59 episode retroactively closed as an 'experiment'.

### 5. Churn metric and reported churn [medium · acknowledged change]

- meeting_006_2026-01-20_ops-planning.txt · [00:52:34] · Priya Nair — "Monthly churn is 2.1 percent."
- meeting_018_2026-02-25_customer-feedback.txt · [00:39:33] · Priya Nair — "Churn came in at 4.8 percent this month."
- meeting_038_2026-04-26_customer-feedback.txt · [00:57:46] · Priya Nair — "we redefined the metric in February to count paused robots as churned. The 2.1 and 4.8 numbers are not comparable."

2.1% was reported to the board on active robots; a month later 4.8% was presented as 'same basis as before', but the April disclosure shows the metric had been redefined in February to count paused robots as churned. The 'same basis' claim was false at the time, and the two figures cannot be compared.

### 6. Hiring headcount plan [medium · acknowledged change]

- meeting_004_2026-01-14_finance-review.txt · [00:47:15] · Maya Chen — "Hiring plan is approved too: 12 new roles this half, mostly engineering and field service."
- meeting_015_2026-02-16_sales-pipeline.txt · [00:33:20] · Maya Chen — "We are putting a hiring freeze in place effective immediately."
- meeting_022_2026-03-09_product-review.txt · [01:13:11] · Maya Chen — "we will open 5 critical roles despite the freeze."
- meeting_035_2026-04-17_sales-pipeline.txt · [00:15:40] · Maya Chen — "The hiring freeze is back on, no exceptions this time."
- meeting_047_2026-05-23_leadership-meeting.txt · [00:55:52] · Maya Chen — "We are opening 20 new roles this quarter."
- meeting_056_2026-06-19_ops-planning.txt · [01:07:38] · Maya Chen — "we approved 12 roles in January, froze, unfroze 5, froze again, and now 20."

Headcount swung from 12 approved roles to a full freeze, a 5-role exception, a renewed freeze pausing those 5, and then 20 roles. The June meeting explicitly acknowledges the sequence, but no reconciled plan was recorded beyond 'now 20'.

### 7. Office and remote policy [medium · acknowledged change]

- meeting_008_2026-01-26_customer-feedback.txt · [00:36:15] · Sofia Rossi — "Remote policy is final: two days in office, three days remote, and we are not renewing the second floor lease."
- meeting_028_2026-03-27_customer-feedback.txt · [01:09:17] · Sofia Rossi — "we renewed the second floor lease for another year and we are moving to four days in office."
- meeting_047_2026-05-23_leadership-meeting.txt · [01:16:38] · Sofia Rossi — "fully remote-first from July, and we will sublease the second floor we renewed in March."

The policy was declared 'final' as two days in office with no lease renewal, reversed to four days in office with a renewed lease, then reversed to fully remote-first with the renewed floor to be subleased. Two separate 'final' claims were overturned within four months.

## Decision trace

| Decision | Status | History (cited) |
|---|---|---|
| Cloud hosting vendor for Atlas | standing | 2026-01-14: CloudForge selected and evaluation agreement signed. (meeting_004_2026-01-14_finance-review.txt · [00:41:10] · Daniel Okafor — "our cloud vendor for Atlas is CloudForge.")<br>2026-02-25: Switched to DataNest for better egress terms. (meeting_018_2026-02-25_customer-feedback.txt · [00:14:08] · Daniel Okafor — "we are switching from CloudForge to DataNest for Atlas hosting.")<br>2026-03-27: Reverted to CloudForge after DataNest latency problems. (meeting_028_2026-03-27_customer-feedback.txt · [00:49:00] · Daniel Okafor — "We are back on CloudForge.")<br>2026-04-26: DataNest analytics pilot run in parallel; no consolidation decision. (meeting_038_2026-04-26_customer-feedback.txt · [00:58:30] · Daniel Okafor — "We are running a DataNest pilot for the analytics workload in parallel with CloudForge.")<br>2026-06-04: Final decision: CloudForge for all workloads; DataNest pilot closed. (meeting_051_2026-06-04_weekly-sync.txt · [00:36:44] · Daniel Okafor — "Final vendor decision: CloudForge for everything, including analytics. The DataNest pilot is closed.") |
| Atlas launch date | standing | 2026-01-08: Declared locked at June 15. (meeting_002_2026-01-08_product-review.txt · [01:06:27] · Lucas Meyer — "the Atlas launch date is locked: June 15.")<br>2026-02-07: Moved to July 1 for navigation-stack hardening. (meeting_012_2026-02-07_product-review.txt · [00:20:58] · Lucas Meyer — "we are moving Atlas launch to July 1.")<br>2026-03-09: Moved to July 15 after safety certification slipped. (meeting_022_2026-03-09_product-review.txt · [00:58:27] · Lucas Meyer — "Atlas launch moves to July 15.")<br>2026-04-08: Moved to August 1; July judged unrealistic. (meeting_032_2026-04-08_product-review.txt · [00:22:38] · Lucas Meyer — "Launch date is now August 1.")<br>2026-05-11: Committed to customers for August 15. (meeting_043_2026-05-11_engineering-standup.txt · [00:18:42] · Lucas Meyer — "Atlas launch is August 15. That is the date we commit to customers from today.")<br>2026-06-19: Board pack restates launch August 15. (meeting_056_2026-06-19_ops-planning.txt · [00:36:26] · Priya Nair — "Atlas budget $1.2 million as originally approved, forecast spend $1.35 million, launch August 15.") |
| Atlas program budget | unclear | 2026-01-08: Board approved $1.2M for the full year. (meeting_002_2026-01-08_product-review.txt · [00:45:23] · Priya Nair — "the board approved a Project Atlas budget of $1.2 million for the full year.")<br>2026-01-26: Reconfirmed at $1.2M with board approval required above it. (meeting_008_2026-01-26_customer-feedback.txt · [00:38:48] · Priya Nair — "Confirming again, Atlas budget is $1.2 million.")<br>2026-02-07: Cap cut to $900k for cash safety. (meeting_012_2026-02-07_product-review.txt · [00:18:27] · Priya Nair — "the Atlas budget cap is now $900k.")<br>2026-03-18: Working number raised to $1.5M including hardware revision. (meeting_025_2026-03-18_sales-pipeline.txt · [00:38:51] · Priya Nair — "the working number is $1.5 million now that the hardware revision is included.")<br>2026-04-08: Declared final at $950k as the ceiling. (meeting_032_2026-04-08_product-review.txt · [00:53:38] · Priya Nair — "Final Atlas budget is $950k.")<br>2026-05-11: Forecast spend stated as $1.35M, finance to reconcile. (meeting_043_2026-05-11_engineering-standup.txt · [00:53:15] · Priya Nair — "Forecast Atlas spend for the year is $1.35 million")<br>2026-06-19: Board pack restates $1.2M approved with $1.35M forecast. (meeting_056_2026-06-19_ops-planning.txt · [00:36:26] · Priya Nair — "Atlas budget $1.2 million as originally approved, forecast spend $1.35 million, launch August 15.") |
| Robot list pricing | standing | 2026-01-20: $49 per robot per month settled with no exceptions. (meeting_006_2026-01-20_ops-planning.txt · [00:23:16] · Tom Becker — "Pricing is settled at $49 per robot per month.")<br>2026-02-16: List price raised to $59. (meeting_015_2026-02-16_sales-pipeline.txt · [00:56:04] · Tom Becker — "we raised list pricing to $59 per robot per month last week.")<br>2026-03-18: $49 restated as the only price; $59 dismissed as a pilot quote. (meeting_025_2026-03-18_sales-pipeline.txt · [00:55:18] · Tom Becker — "It has always been $49; if a customer mentions $59 that was a pilot quote.")<br>2026-04-17: Enterprise tier added at $79. (meeting_035_2026-04-17_sales-pipeline.txt · [00:52:14] · Tom Becker — "Enterprise pricing tier launches at $79 per robot per month.")<br>2026-06-04: Board summary: standard $49, enterprise $79; $59 experiment closed. (meeting_051_2026-06-04_weekly-sync.txt · [00:40:04] · Tom Becker — "Pricing summary for the board: standard $49, enterprise $79. The $59 experiment is done.") |
| Hiring headcount plan | standing | 2026-01-14: 12 roles approved for the half. (meeting_004_2026-01-14_finance-review.txt · [00:47:15] · Maya Chen — "Hiring plan is approved too: 12 new roles this half, mostly engineering and field service.")<br>2026-02-16: Hiring freeze imposed. (meeting_015_2026-02-16_sales-pipeline.txt · [00:33:20] · Maya Chen — "We are putting a hiring freeze in place effective immediately.")<br>2026-03-09: 5 critical roles exempted from the freeze. (meeting_022_2026-03-09_product-review.txt · [01:13:11] · Maya Chen — "we will open 5 critical roles despite the freeze.")<br>2026-04-17: Freeze reinstated and the 5 roles paused. (meeting_035_2026-04-17_sales-pipeline.txt · [00:15:40] · Maya Chen — "The hiring freeze is back on, no exceptions this time.")<br>2026-05-23: Freeze lifted; 20 roles opened this quarter. (meeting_047_2026-05-23_leadership-meeting.txt · [00:55:52] · Maya Chen — "We are opening 20 new roles this quarter.")<br>2026-06-19: Sequence acknowledged; current number 20. (meeting_056_2026-06-19_ops-planning.txt · [01:07:38] · Maya Chen — "we approved 12 roles in January, froze, unfroze 5, froze again, and now 20.") |
| Office and remote policy | reversed | 2026-01-26: Declared final: two days in office, second-floor lease not renewed. (meeting_008_2026-01-26_customer-feedback.txt · [00:36:15] · Sofia Rossi — "Remote policy is final: two days in office, three days remote, and we are not renewing the second floor lease.")<br>2026-03-27: Lease renewed and attendance raised to four days in office. (meeting_028_2026-03-27_customer-feedback.txt · [01:09:17] · Sofia Rossi — "we renewed the second floor lease for another year and we are moving to four days in office.")<br>2026-05-23: Reversed to fully remote-first; renewed floor to be subleased. (meeting_047_2026-05-23_leadership-meeting.txt · [01:16:38] · Sofia Rossi — "fully remote-first from July, and we will sublease the second floor we renewed in March.") |
| Churn metric definition | superseded | 2026-01-20: Board churn reported as 2.1% calculated on active robots. (meeting_006_2026-01-20_ops-planning.txt · [00:52:34] · Priya Nair — "Monthly churn is 2.1 percent.")<br>2026-02-25: 4.8% reported, claimed to be the same basis. (meeting_018_2026-02-25_customer-feedback.txt · [00:39:33] · Priya Nair — "Churn came in at 4.8 percent this month.")<br>2026-04-26: Metric disclosed as redefined in February (paused robots count as churned); earlier numbers not comparable. (meeting_038_2026-04-26_customer-feedback.txt · [00:57:46] · Priya Nair — "we redefined the metric in February to count paused robots as churned. The 2.1 and 4.8 numbers are not comparable.") |

## Timeline

| Date | Event | Citation |
|---|---|---|
| 2026-01-08 | Board-approved Atlas budget set at $1.2M for the full year. | meeting_002_2026-01-08_product-review.txt · [00:45:23] · Priya Nair — "the board approved a Project Atlas budget of $1.2 million for the full year. That is the number we plan against." |
| 2026-01-08 | Atlas launch date declared locked at June 15. | meeting_002_2026-01-08_product-review.txt · [01:06:27] · Lucas Meyer — "the Atlas launch date is locked: June 15." |
| 2026-01-14 | CloudForge chosen as the Atlas cloud vendor. | meeting_004_2026-01-14_finance-review.txt · [00:41:10] · Daniel Okafor — "our cloud vendor for Atlas is CloudForge." |
| 2026-01-14 | Hiring plan approved: 12 roles this half. | meeting_004_2026-01-14_finance-review.txt · [00:47:15] · Maya Chen — "Hiring plan is approved too: 12 new roles this half, mostly engineering and field service." |
| 2026-01-20 | Robot pricing settled at $49 per robot per month. | meeting_006_2026-01-20_ops-planning.txt · [00:23:16] · Tom Becker — "Pricing is settled at $49 per robot per month." |
| 2026-01-20 | Monthly churn reported as 2.1% on active robots. | meeting_006_2026-01-20_ops-planning.txt · [00:52:34] · Priya Nair — "Monthly churn is 2.1 percent." |
| 2026-01-26 | Remote policy declared final (two days in office) and second-floor lease not to be renewed. | meeting_008_2026-01-26_customer-feedback.txt · [00:36:15] · Sofia Rossi — "Remote policy is final: two days in office, three days remote, and we are not renewing the second floor lease." |
| 2026-01-26 | Atlas budget reconfirmed at $1.2M. | meeting_008_2026-01-26_customer-feedback.txt · [00:38:48] · Priya Nair — "Confirming again, Atlas budget is $1.2 million." |
| 2026-02-07 | Atlas budget cap cut to $900k. | meeting_012_2026-02-07_product-review.txt · [00:18:27] · Priya Nair — "the Atlas budget cap is now $900k." |
| 2026-02-07 | Atlas launch moved to July 1. | meeting_012_2026-02-07_product-review.txt · [00:20:58] · Lucas Meyer — "we are moving Atlas launch to July 1." |
| 2026-02-16 | Hiring freeze imposed. | meeting_015_2026-02-16_sales-pipeline.txt · [00:33:20] · Maya Chen — "We are putting a hiring freeze in place effective immediately." |
| 2026-02-16 | List price raised to $59 per robot per month. | meeting_015_2026-02-16_sales-pipeline.txt · [00:56:04] · Tom Becker — "we raised list pricing to $59 per robot per month last week." |
| 2026-02-25 | Atlas hosting switched from CloudForge to DataNest. | meeting_018_2026-02-25_customer-feedback.txt · [00:14:08] · Daniel Okafor — "we are switching from CloudForge to DataNest for Atlas hosting." |
| 2026-02-25 | Churn reported as 4.8%, claimed to be on the same basis. | meeting_018_2026-02-25_customer-feedback.txt · [00:39:33] · Priya Nair — "Churn came in at 4.8 percent this month." |
| 2026-03-09 | Atlas launch moved to July 15. | meeting_022_2026-03-09_product-review.txt · [00:58:27] · Lucas Meyer — "Atlas launch moves to July 15." |
| 2026-03-09 | Five critical roles opened despite the hiring freeze. | meeting_022_2026-03-09_product-review.txt · [01:13:11] · Maya Chen — "we will open 5 critical roles despite the freeze." |
| 2026-03-18 | Atlas budget working number raised to $1.5M. | meeting_025_2026-03-18_sales-pipeline.txt · [00:38:51] · Priya Nair — "the working number is $1.5 million now that the hardware revision is included." |
| 2026-03-18 | Pricing restated as $49, claiming it was always $49. | meeting_025_2026-03-18_sales-pipeline.txt · [00:55:18] · Tom Becker — "It has always been $49; if a customer mentions $59 that was a pilot quote." |
| 2026-03-27 | Hosting reverted to CloudForge after DataNest latency problems. | meeting_028_2026-03-27_customer-feedback.txt · [00:49:00] · Daniel Okafor — "We are back on CloudForge." |
| 2026-03-27 | Second-floor lease renewed and office attendance raised to four days. | meeting_028_2026-03-27_customer-feedback.txt · [01:09:17] · Sofia Rossi — "we renewed the second floor lease for another year and we are moving to four days in office." |
| 2026-04-08 | Atlas budget declared final at $950k. | meeting_032_2026-04-08_product-review.txt · [00:53:38] · Priya Nair — "Final Atlas budget is $950k." |
| 2026-04-08 | Atlas launch moved to August 1. | meeting_032_2026-04-08_product-review.txt · [00:22:38] · Lucas Meyer — "Launch date is now August 1." |
| 2026-04-17 | Enterprise pricing tier launched at $79. | meeting_035_2026-04-17_sales-pipeline.txt · [00:52:14] · Tom Becker — "Enterprise pricing tier launches at $79 per robot per month." |
| 2026-04-17 | Hiring freeze reinstated, pausing the five March roles. | meeting_035_2026-04-17_sales-pipeline.txt · [00:15:40] · Maya Chen — "The hiring freeze is back on, no exceptions this time." |
| 2026-04-26 | Churn metric disclosed as redefined; 2.1 and 4.8 not comparable. | meeting_038_2026-04-26_customer-feedback.txt · [00:57:46] · Priya Nair — "we redefined the metric in February to count paused robots as churned. The 2.1 and 4.8 numbers are not comparable." |
| 2026-04-26 | Parallel DataNest analytics pilot opened with no consolidation decision. | meeting_038_2026-04-26_customer-feedback.txt · [00:58:30] · Daniel Okafor — "We are running a DataNest pilot for the analytics workload in parallel with CloudForge." |
| 2026-05-11 | Atlas launch committed to customers for August 15. | meeting_043_2026-05-11_engineering-standup.txt · [00:18:42] · Lucas Meyer — "Atlas launch is August 15. That is the date we commit to customers from today." |
| 2026-05-11 | Atlas spend forecast stated as $1.35M. | meeting_043_2026-05-11_engineering-standup.txt · [00:53:15] · Priya Nair — "Forecast Atlas spend for the year is $1.35 million" |
| 2026-05-23 | Twenty new roles opened; hiring freeze declared over. | meeting_047_2026-05-23_leadership-meeting.txt · [00:55:52] · Maya Chen — "We are opening 20 new roles this quarter." |
| 2026-05-23 | Policy reversed to fully remote-first; renewed floor to be subleased. | meeting_047_2026-05-23_leadership-meeting.txt · [01:16:38] · Sofia Rossi — "fully remote-first from July, and we will sublease the second floor we renewed in March." |
| 2026-06-04 | Final vendor decision: CloudForge for everything; DataNest pilot closed. | meeting_051_2026-06-04_weekly-sync.txt · [00:36:44] · Daniel Okafor — "Final vendor decision: CloudForge for everything, including analytics. The DataNest pilot is closed." |
| 2026-06-04 | Pricing summary: standard $49, enterprise $79; $59 experiment closed. | meeting_051_2026-06-04_weekly-sync.txt · [00:40:04] · Tom Becker — "Pricing summary for the board: standard $49, enterprise $79. The $59 experiment is done." |
| 2026-06-19 | Board pack restates $1.2M approved budget, $1.35M forecast and August 15 launch. | meeting_056_2026-06-19_ops-planning.txt · [00:36:26] · Priya Nair — "Atlas budget $1.2 million as originally approved, forecast spend $1.35 million, launch August 15." |
| 2026-06-19 | Headcount history acknowledged as 12 roles, freeze, 5 unfrozen, freeze, now 20. | meeting_056_2026-06-19_ops-planning.txt · [01:07:38] · Maya Chen — "we approved 12 roles in January, froze, unfroze 5, froze again, and now 20." |

## Open commitments

| Commitment | Owner | Due | Citation |
|---|---|---|---|
| Deliver Atlas launch on August 15 as the customer-committed date | Lucas Meyer | 2026-08-15 | meeting_043_2026-05-11_engineering-standup.txt · [00:18:42] · Lucas Meyer — "Atlas launch is August 15. That is the date we commit to customers from today." |
| Reconcile the $1.2M approved Atlas budget against the $1.35M forecast for the board pack | Priya Nair | not stated | meeting_056_2026-06-19_ops-planning.txt · [00:36:26] · Priya Nair — "Atlas budget $1.2 million as originally approved, forecast spend $1.35 million, launch August 15." |
| Open 20 new roles this quarter | Maya Chen | 2026 Q2 | meeting_047_2026-05-23_leadership-meeting.txt · [00:55:52] · Maya Chen — "We are opening 20 new roles this quarter." |
| Sublease the second floor after moving to remote-first | Sofia Rossi | July 2026 | meeting_047_2026-05-23_leadership-meeting.txt · [01:16:38] · Sofia Rossi — "fully remote-first from July, and we will sublease the second floor we renewed in March." |
