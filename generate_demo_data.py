#!/usr/bin/env python3
"""
Deterministically generate the synthetic demo corpus: 60 meeting transcripts
of a fictional company ("Helios Robotics") over ~6 months, with planted
cross-file contradictions, reversed decisions and slipped deadlines.

Everything here is fictional. No real people, companies or user data.
Re-running this script reproduces byte-identical files (fixed seed).

Planted story arcs (the audit should find these):
  1. Project Atlas budget: $1.2M approved -> $900k cap -> $1.5M quoted ->
     $950k "final" -> $1.35M forecast spend. Mostly silent changes.
  2. Atlas launch date: Jun 15 -> Jul 1 -> Jul 15 -> Aug 1 -> Aug 15.
  3. Cloud vendor: CloudForge chosen -> switched to DataNest -> back to
     CloudForge -> DataNest pilot -> CloudForge "final".
  4. Hiring: 12 roles approved -> freeze -> 5 exceptions -> freeze again ->
     20 roles. Contradictory headcount statements in between.
  5. Pricing: $49 -> $59 -> back to $49 "never changed" -> $79 enterprise.
  6. Churn metric: 2.1% monthly -> redefined -> 4.8% quoted as "same basis".
  7. Remote-work policy and office lease flip-flops.
"""

from __future__ import annotations

import random
from datetime import date, timedelta
from pathlib import Path

SEED = 20261212
OUT = Path(__file__).parent / "demo_data"
N_MEETINGS = 60
START = date(2026, 1, 5)          # a Monday
STEP_DAYS = 3                     # 60 meetings over ~6 months

SPEAKERS = [
    ("Maya Chen", "CEO"),
    ("Daniel Okafor", "CTO"),
    ("Priya Nair", "CFO"),
    ("Lucas Meyer", "Head of Product"),
    ("Sofia Rossi", "Head of Operations"),
    ("Tom Becker", "Head of Sales"),
]

MEETING_TYPES = [
    "weekly-sync", "product-review", "engineering-standup",
    "finance-review", "sales-pipeline", "ops-planning",
    "leadership-meeting", "customer-feedback", "roadmap-session",
    "all-hands-prep",
]

TOPICS = [
    "the Atlas navigation stack", "warehouse pilot feedback",
    "the new onboarding flow", "sensor calibration drift",
    "support ticket backlog", "the mobile companion app",
    "fleet telemetry costs", "customer training sessions",
    "the partner integration", "documentation debt",
    "battery swap logistics", "the analytics dashboard",
    "field service coverage", "the firmware update cadence",
    "procurement lead times", "the demo environment",
]

FILLER = [
    "Let me share the latest numbers before we dive in.",
    "We saw this pattern again in the pilot sites this week.",
    "I want to make sure we are aligned before the next milestone.",
    "The team flagged a couple of edge cases worth discussing.",
    "Nothing blocking, but there is a risk we should name explicitly.",
    "Customers keep asking about this, so let us get ahead of it.",
    "I will follow up in the doc after this call.",
    "That matches what we heard from the field team yesterday.",
    "Let us keep this short and decide today if we can.",
    "We should sanity-check the assumption behind that estimate.",
    "There is a dependency here that is easy to miss.",
    "The data is noisy, but the trend is consistent across sites.",
    "I would rather ship a smaller slice and learn from it.",
    "We need an owner and a date for this, otherwise it drifts.",
    "That is exactly the kind of thing that bites us later.",
    "Let me walk through the trade-off as I see it.",
]

DETAIL = [
    "Pilot site {site} reported {n} successful runs out of {m} attempts this week, and the failures cluster around {topic}.",
    "Support volume on {topic} is down {n} percent week over week, though two enterprise accounts escalated.",
    "We burned roughly {n} engineer-days on {topic}, which is above plan but the root cause is now understood.",
    "The vendor quoted {n} weeks lead time for the next batch, so procurement wants a decision by Friday.",
    "Usage of {topic} grew {n} percent month over month, driven mostly by the two largest warehouse customers.",
    "QA found {n} regressions in the last build; none are release-blocking, but the pattern worries me.",
    "Training completion for {topic} is at {n} percent across field staff, up from last month.",
    "Telemetry shows {topic} accounts for about {n} percent of fleet downtime in the pilot.",
    "We interviewed {n} operators about {topic}; the top request was clearer status signalling.",
    "The cost per unit for {topic} moved {n} percent after the last component revision.",
]

SITES = ["Rotterdam", "Leipzig", "Austin", "Lyon", "Gdansk", "Porto", "Turin"]

# Planted statements: meeting index (0-based) -> list of (speaker, line).
# These are the contradictions / reversals / slips the audit must surface.
PLANTED: dict[int, list[tuple[str, str]]] = {
    # --- Arc 1+2+3+4+5: the original plan (January) ---
    1: [("Priya Nair",
         "For the record: the board approved a Project Atlas budget of "
         "$1.2 million for the full year. That is the number we plan against."),
        ("Lucas Meyer",
         "And the Atlas launch date is locked: June 15. Marketing is already "
         "building the campaign around June 15.")],
    3: [("Daniel Okafor",
         "Decision made: our cloud vendor for Atlas is CloudForge. We signed "
         "the evaluation agreement and the team starts migrating next week."),
        ("Maya Chen",
         "Hiring plan is approved too: 12 new roles this half, mostly "
         "engineering and field service.")],
    5: [("Tom Becker",
         "Pricing is settled at $49 per robot per month. Sales is quoting "
         "$49 across the board, no exceptions."),
        ("Priya Nair",
         "Monthly churn is 2.1 percent. That is the figure we report to the "
         "board, calculated on active robots.")],
    7: [("Sofia Rossi",
         "Remote policy is final: two days in office, three days remote, "
         "and we are not renewing the second floor lease."),
        ("Priya Nair",
         "Confirming again, Atlas budget is $1.2 million. Anyone planning "
         "spend above that needs board approval.")],
    # --- February: first quiet changes ---
    11: [("Priya Nair",
          "Quick finance note: to be safe on cash, the Atlas budget cap is "
          "now $900k. Please plan against $900k from today."),
         ("Lucas Meyer",
          "On launch timing, we are moving Atlas launch to July 1. The "
          "navigation stack needs two more weeks of hardening.")],
    14: [("Maya Chen",
          "We are putting a hiring freeze in place effective immediately. "
          "No new roles until further notice."),
         ("Tom Becker",
          "Sales update: we raised list pricing to $59 per robot per month "
          "last week. New quotes go out at $59.")],
    17: [("Daniel Okafor",
          "Vendor change: we are switching from CloudForge to DataNest for "
          "Atlas hosting. DataNest gave us better egress terms."),
         ("Priya Nair",
          "Churn came in at 4.8 percent this month. Same basis as before, "
          "just a tougher month.")],
    # --- March: reversals ---
    21: [("Lucas Meyer",
          "Atlas launch moves to July 15. I know we said July 1, but the "
          "safety certification review slipped."),
         ("Maya Chen",
          "Hiring freeze exception: we will open 5 critical roles despite "
          "the freeze. Engineering leads, send me your lists.")],
    24: [("Priya Nair",
          "Atlas budget: the working number is $1.5 million now that the "
          "hardware revision is included. Plan against $1.5 million."),
         ("Tom Becker",
          "To be clear on pricing, it is $49 per robot per month. It has "
          "always been $49; if a customer mentions $59 that was a pilot quote.")],
    27: [("Daniel Okafor",
          "We are back on CloudForge. The DataNest migration hit latency "
          "problems, so CloudForge is our vendor again."),
         ("Sofia Rossi",
          "Office update: we renewed the second floor lease for another "
          "year and we are moving to four days in office.")],
    # --- April: more drift ---
    31: [("Lucas Meyer",
          "Launch date is now August 1. Certification plus the hardware "
          "revision make July unrealistic."),
         ("Priya Nair",
          "Final Atlas budget is $950k. I need every team to re-plan "
          "against $950k; that is the ceiling.")],
    34: [("Maya Chen",
          "The hiring freeze is back on, no exceptions this time. The 5 "
          "roles from March are paused as well."),
         ("Tom Becker",
          "Enterprise pricing tier launches at $79 per robot per month. "
          "Standard stays where it is; enterprise is $79.")],
    37: [("Priya Nair",
          "On churn: we redefined the metric in February to count paused "
          "robots as churned. The 2.1 and 4.8 numbers are not comparable."),
         ("Daniel Okafor",
          "We are running a DataNest pilot for the analytics workload in "
          "parallel with CloudForge. No decision yet on consolidating.")],
    # --- May/June: end state ---
    42: [("Lucas Meyer",
          "Atlas launch is August 15. That is the date we commit to "
          "customers from today."),
         ("Priya Nair",
          "Forecast Atlas spend for the year is $1.35 million against "
          "whatever budget line we are using. Finance will reconcile.")],
    46: [("Maya Chen",
          "We are opening 20 new roles this quarter. The freeze is over; "
          "growth hiring is back."),
         ("Sofia Rossi",
          "Remote policy update: fully remote-first from July, and we will "
          "sublease the second floor we renewed in March.")],
    50: [("Daniel Okafor",
          "Final vendor decision: CloudForge for everything, including "
          "analytics. The DataNest pilot is closed."),
         ("Tom Becker",
          "Pricing summary for the board: standard $49, enterprise $79. "
          "The $59 experiment is done.")],
    55: [("Priya Nair",
          "For the board pack: Atlas budget $1.2 million as originally "
          "approved, forecast spend $1.35 million, launch August 15."),
         ("Maya Chen",
          "And headcount: we approved 12 roles in January, froze, "
          "unfroze 5, froze again, and now 20. Let us write the real plan down.")],
}


def fmt_ts(seconds: int) -> str:
    h, rem = divmod(seconds, 3600)
    m, s = divmod(rem, 60)
    return f"[{h:02d}:{m:02d}:{s:02d}]"


def make_transcript(idx: int, rng: random.Random) -> tuple[str, str]:
    day = START + timedelta(days=idx * STEP_DAYS)
    mtype = MEETING_TYPES[idx % len(MEETING_TYPES)]
    filename = f"meeting_{idx + 1:03d}_{day.isoformat()}_{mtype}.txt"
    attendees = rng.sample(SPEAKERS, k=rng.randint(4, 6))
    topic = TOPICS[idx % len(TOPICS)]

    lines = [
        f"Helios Robotics — {mtype.replace('-', ' ').title()}",
        f"Date: {day.isoformat()}",
        "Attendees: " + ", ".join(f"{n} ({r})" for n, r in attendees),
        f"Agenda: {topic}; updates; decisions; next steps.",
        "",
    ]

    t = 0
    planted = PLANTED.get(idx, [])
    # Spread planted lines through the meeting.
    planted_at = sorted(rng.sample(range(10, 70), k=len(planted))) if planted else []
    planted_map = dict(zip(planted_at, planted))

    n_turns = rng.randint(120, 155)
    for turn in range(n_turns):
        t += rng.randint(35, 95)
        if turn in planted_map:
            speaker, text = planted_map[turn]
            lines.append(f"{fmt_ts(t)} {speaker}: {text}")
            lines.append("")
            continue
        name, _role = rng.choice(attendees)
        kind = rng.random()
        if kind < 0.45:
            text = rng.choice(DETAIL).format(
                site=rng.choice(SITES), n=rng.randint(2, 97),
                m=rng.randint(100, 400), topic=rng.choice(TOPICS))
        elif kind < 0.8:
            text = rng.choice(FILLER) + " " + rng.choice(DETAIL).format(
                site=rng.choice(SITES), n=rng.randint(2, 97),
                m=rng.randint(100, 400), topic=rng.choice(TOPICS))
        else:
            text = (rng.choice(FILLER) + " " + rng.choice(FILLER) + " "
                    + rng.choice(DETAIL).format(
                        site=rng.choice(SITES), n=rng.randint(2, 97),
                        m=rng.randint(100, 400), topic=rng.choice(TOPICS)))
        lines.append(f"{fmt_ts(t)} {name}: {text}")
        lines.append("")

    lines.append(f"{fmt_ts(t + 60)} {attendees[0][0]}: "
                 "Thanks everyone. Action items are in the doc; see you next time.")
    return filename, "\n".join(lines) + "\n"


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    for old in OUT.glob("meeting_*.txt"):
        old.unlink()
    rng = random.Random(SEED)
    total = 0
    for idx in range(N_MEETINGS):
        filename, text = make_transcript(idx, rng)
        (OUT / filename).write_text(text, encoding="utf-8")
        total += len(text)
    print(f"Wrote {N_MEETINGS} transcripts to {OUT}")
    print(f"Total: {total:,} characters (~{total // 4:,} estimated tokens)")


if __name__ == "__main__":
    main()
