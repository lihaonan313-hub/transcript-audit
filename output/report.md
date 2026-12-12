# Transcript Audit — Real Savant Run (2026-12-12)

60 transcripts, 346,664 prompt tokens in ONE request to subq-savant-1.4. All 7 planted contradiction threads found.

Timeline events: 34 · Contradictions: 7 · Decision traces: 7 · Open commitments: 8

## Atlas launch date
{
  "id": "C1",
  "topic": "Atlas launch date",
  "severity": "high",
  "summary": "The launch date was declared locked, then moved four times across the corpus, from June 15 to August 15.",
  "sides": [
    {
      "date": "2026-01-08",
      "file": "meeting_002_2026-01-08_product-review.txt",
      "timestamp": "01:06:27",
      "speaker": "Lucas Meyer",
      "claim": "And the Atlas launch date is locked: June 15. Marketing is already building the campaign around June 15."
    },
    {
      "date": "2026-02-07",
      "file": "meeting_012_2026-02-07_product-review.txt",
      "timestamp": "00:20:58",
      "speaker": "Lucas Meyer",
      "claim": "On launch timing, we are moving Atlas launch to July 1. The navigation stack needs two more weeks of hardening."
    },
    {
      "date": "2026-03-09",
      "file": "meeting_022_2026-03-09_product-review.txt",
      "timestamp": "00:58:27",
      "speaker": "Lucas Meyer",
      "claim": "Atlas launch moves to July 15. I know we said July 1, but the safety certification review slipped."
    },
    {
      "date": "2026-04-08",
      "file": "meeting_032_2026-04-08_product-review.txt",
      "timestamp": "00:22:38",
      "speaker": "Lucas Meyer",
      "claim": "Launch date is now August 1. Certification plus the hardware revision make July unrealistic."
    },
    {
      "date": "2026-05-11",
      "file": "meeting_043_2026-05-11_engineering-standup.txt",
      "timestamp": "00:18:42",
      "speaker": "Lucas Meyer",
      "claim": "Atlas launch is August 15. That is the date we commit to customers from today."
    }
  ],
  "resolution": "Latest statement is August 15, repeated in the 2026-06-19 board pack. Earlier dates are superseded, but the word locked at the first statement proved unreliable."
}

## Atlas budget
{
  "id": "C2",
  "topic": "Atlas budget",
  "severity": "high",
  "summary": "Five different Atlas figures were issued as authoritative at different times: $1.2M approved, $900k cap, $1.5M working number, $950k ceiling, and $1.35M forecast. The final board-pack framing still pairs a $1.2M approved budget with a $1.35M forecast.",
  "sides": [
    {
      "date": "2026-01-08",
      "file": "meeting_002_2026-01-08_product-review.txt",
      "timestamp": "00:45:23",
      "speaker": "Priya Nair",
      "claim": "For the record: the board approved a Project Atlas budget of $1.2 million for the full year. That is the number we plan against."
    },
    {
      "date": "2026-01-26",
      "file": "meeting_008_2026-01-26_customer-feedback.txt",
      "timestamp": "00:38:48",
      "speaker": "Priya Nair",
      "claim": "Confirming again, Atlas budget is $1.2 million. Anyone planning spend above that needs board approval."
    },
    {
      "date": "2026-02-07",
      "file": "meeting_012_2026-02-07_product-review.txt",
      "timestamp": "00:18:27",
      "speaker": "Priya Nair",
      "claim": "Quick finance note: to be safe on cash, the Atlas budget cap is now $900k. Please plan against $900k from today."
    },
    {
      "date": "2026-03-18",
      "file": "meeting_025_2026-03-18_sales-pipeline.txt",
      "timestamp": "00:38:51",
      "speaker": "Priya Nair",
      "claim": "Atlas budget: the working number is $1.5 million now that the hardware revision is included. Plan against $1.5 million."
    },
    {
      "date": "2026-04-08",
      "file": "meeting_032_2026-04-08_product-review.txt",
      "timestamp": "00:53:38",
      "speaker": "Priya Nair",
      "claim": "Final Atlas budget is $950k. I need every team to re-plan against $950k; that is the ceiling."
    },
    {
      "date": "2026-05-11",
      "file": "meeting_043_2026-05-11_engineering-standup.txt",
      "timestamp": "00:53:15",
      "speaker": "Priya Nair",
      "claim": "Forecast Atlas spend for the year is $1.35 million against whatever budget line we are using. Finance will reconcile."
    },
    {
      "date": "2026-06-19",
      "file": "meeting_056_2026-06-19_ops-planning.txt",
      "timestamp": "00:36:26",
      "speaker": "Priya Nair",
      "claim": "For the board pack: Atlas budget $1.2 million as originally approved, forecast spend $1.35 million, launch August 15."
    }
  ],
  "resolution": "Unresolved. No transcript states that a single ceiling replaced the others; the last board-pack figures still contain both an approved budget and a higher forecast."
}

## Robot pricing
{
  "id": "C3",
  "topic": "Robot pricing",
  "severity": "medium",
  "summary": "Pricing moved from $49 settled, to $59 list, to a statement that it was always $49, to a $79 enterprise tier, and finally to a $49 standard and $79 enterprise summary with the $59 experiment ended.",
  "sides": [
    {
      "date": "2026-01-20",
      "file": "meeting_006_2026-01-20_ops-planning.txt",
      "timestamp": "00:23:16",
      "speaker": "Tom Becker",
      "claim": "Pricing is settled at $49 per robot per month. Sales is quoting $49 across the board, no exceptions."
    },
    {
      "date": "2026-02-16",
      "file": "meeting_015_2026-02-16_sales-pipeline.txt",
      "timestamp": "00:56:04",
      "speaker": "Tom Becker",
      "claim": "Sales update: we raised list pricing to $59 per robot per month last week. New quotes go out at $59."
    },
    {
      "date": "2026-03-18",
      "file": "meeting_025_2026-03-18_sales-pipeline.txt",
      "timestamp": "00:55:18",
      "speaker": "Tom Becker",
      "claim": "To be clear on pricing, it is $49 per robot per month. It has always been $49; if a customer mentions $59 that was a pilot quote."
    },
    {
      "date": "2026-04-17",
      "file": "meeting_035_2026-04-17_sales-pipeline.txt",
      "timestamp": "00:52:14",
      "speaker": "Tom Becker",
      "claim": "Enterprise pricing tier launches at $79 per robot per month. Standard stays where it is; enterprise is $79."
    },
    {
      "date": "2026-06-04",
      "file": "meeting_051_2026-06-04_weekly-sync.txt",
      "timestamp": "00:40:04",
      "speaker": "Tom Becker",
      "claim": "Pricing summary for the board: standard $49, enterprise $79. The $59 experiment is done."
    }
  ],
  "resolution": "The 2026-06-04 summary is the latest position. The claim that $49 was always the price conflicts with the 2026-02-16 statement that list pricing was raised to $59."
}

## Churn metric comparability
{
  "id": "C4",
  "topic": "Churn metric comparability",
  "severity": "medium",
  "summary": "A 4.8 percent churn figure was described as the same basis as the earlier 2.1 percent figure, but a later statement said the metric was redefined in February and the two numbers are not comparable.",
  "sides": [
    {
      "date": "2026-01-20",
      "file": "meeting_006_2026-01-20_ops-planning.txt",
      "timestamp": "00:52:34",
      "speaker": "Priya Nair",
      "claim": "Monthly churn is 2.1 percent. That is the figure we report to the board, calculated on active robots."
    },
    {
      "date": "2026-02-25",
      "file": "meeting_018_2026-02-25_customer-feedback.txt",
      "timestamp": "00:39:33",
      "speaker": "Priya Nair",
      "claim": "Churn came in at 4.8 percent this month. Same basis as before, just a tougher month."
    },
    {
      "date": "2026-04-26",
      "file": "meeting_038_2026-04-26_customer-feedback.txt",
      "timestamp": "00:57:46",
      "speaker": "Priya Nair",
      "claim": "On churn: we redefined the metric in February to count paused robots as churned. The 2.1 and 4.8 numbers are not comparable."
    }
  ],
  "resolution": "The 2026-04-26 statement is the latest and explicitly withdraws comparability; no replacement board figure appears later in the corpus."
}

## Atlas cloud vendor
{
  "id": "C5",
  "topic": "Atlas cloud vendor",
  "severity": "medium",
  "summary": "The vendor decision went CloudForge to DataNest to CloudForge, then a parallel DataNest pilot, then a final CloudForge-only decision.",
  "sides": [
    {
      "date": "2026-01-14",
      "file": "meeting_004_2026-01-14_finance-review.txt",
      "timestamp": "00:41:10",
      "speaker": "Daniel Okafor",
      "claim": "Decision made: our cloud vendor for Atlas is CloudForge. We signed the evaluation agreement and the team starts migrating next week."
    },
    {
      "date": "2026-02-25",
      "file": "meeting_018_2026-02-25_customer-feedback.txt",
      "timestamp": "00:14:08",
      "speaker": "Daniel Okafor",
      "claim": "Vendor change: we are switching from CloudForge to DataNest for Atlas hosting. DataNest gave us better egress terms."
    },
    {
      "date": "2026-03-27",
      "file": "meeting_028_2026-03-27_customer-feedback.txt",
      "timestamp": "00:49:00",
      "speaker": "Daniel Okafor",
      "claim": "We are back on CloudForge. The DataNest migration hit latency problems, so CloudForge is our vendor again."
    },
    {
      "date": "2026-04-26",
      "file": "meeting_038_2026-04-26_customer-feedback.txt",
      "timestamp": "00:58:30",
      "speaker": "Daniel Okafor",
      "claim": "We are running a DataNest pilot for the analytics workload in parallel with CloudForge. No decision yet on consolidating."
    },
    {
      "date": "2026-06-04",
      "file": "meeting_051_2026-06-04_weekly-sync.txt",
      "timestamp": "00:36:44",
      "speaker": "Daniel Okafor",
      "claim": "Final vendor decision: CloudForge for everything, including analytics. The DataNest pilot is closed."
    }
  ],
  "resolution": "Resolved on 2026-06-04 in favor of CloudForge."
}

## Hiring and headcount
{
  "id": "C6",
  "topic": "Hiring and headcount",
  "severity": "high",
  "summary": "Headcount policy reversed repeatedly: 12 roles approved, freeze, 5-role exception, freeze again, then 20 roles.",
  "sides": [
    {
      "date": "2026-01-14",
      "file": "meeting_004_2026-01-14_finance-review.txt",
      "timestamp": "00:47:15",
      "speaker": "Maya Chen",
      "claim": "Hiring plan is approved too: 12 new roles this half, mostly engineering and field service."
    },
    {
      "date": "2026-02-16",
      "file": "meeting_015_2026-02-16_sales-pipeline.txt",
      "timestamp": "00:33:20",
      "speaker": "Maya Chen",
      "claim": "We are putting a hiring freeze in place effective immediately. No new roles until further notice."
    },
    {
      "date": "2026-03-09",
      "file": "meeting_022_2026-03-09_product-review.txt",
      "timestamp": "01:13:11",
      "speaker": "Maya Chen",
      "claim": "Hiring freeze exception: we will open 5 critical roles despite the freeze. Engineering leads, send me your lists."
    },
    {
      "date": "2026-04-17",
      "file": "meeting_035_2026-04-17_sales-pipeline.txt",
      "timestamp": "00:15:40",
      "speaker": "Maya Chen",
      "claim": "The hiring freeze is back on, no exceptions this time. The 5 roles from March are paused as well."
    },
    {
      "date": "2026-05-23",
      "file": "meeting_047_2026-05-23_leadership-meeting.txt",
      "timestamp": "00:55:52",
      "speaker": "Maya Chen",
      "claim": "We are opening 20 new roles this quarter. The freeze is over; growth hiring is back."
    },
    {
      "date": "2026-06-19",
      "file": "meeting_056_2026-06-19_ops-planning.txt",
      "timestamp": "01:07:38",
      "speaker": "Maya Chen",
      "claim": "And headcount: we approved 12 roles in January, froze, unfroze 5, froze again, and now 20. Let us write the real plan down."
    }
  ],
  "resolution": "Latest number is 20 roles, but Maya explicitly said on 2026-06-19 that the real plan still needs to be written down."
}

## Remote and office policy
{
  "id": "C7",
  "topic": "Remote and office policy",
  "severity": "medium",
  "summary": "The office policy reversed from two days in office with no lease renewal, to four days in office with a renewed lease, to fully remote-first with a sublease.",
  "sides": [
    {
      "date": "2026-01-26",
      "file": "meeting_008_2026-01-26_customer-feedback.txt",
      "timestamp": "00:36:15",
      "speaker": "Sofia Rossi",
      "claim": "Remote policy is final: two days in office, three days remote, and we are not renewing the second floor lease."
    },
    {
      "date": "2026-03-27",
      "file": "meeting_028_2026-03-27_customer-feedback.txt",
      "timestamp": "01:09:17",
      "speaker": "Sofia Rossi",
      "claim": "Office update: we renewed the second floor lease for another year and we are moving to four days in office."
    },
    {
      "date": "2026-05-23",
      "file": "meeting_047_2026-05-23_leadership-meeting.txt",
      "timestamp": "01:16:38",
      "speaker": "Sofia Rossi",
      "claim": "Remote policy update: fully remote-first from July, and we will sublease the second floor we renewed in March."
    }
  ],
  "resolution": "Latest policy is fully remote-first from July, but the sublease and the actual transition are not confirmed later in the corpus."
}
