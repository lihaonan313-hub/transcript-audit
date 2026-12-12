# Transcript Audit — read every meeting at once, catch what changed

**Built with SubQ Savant for the Contextmaxxing Competition — Best Document Intelligence.**

Point Transcript Audit at a folder of meeting/interview transcripts. It sends
the **entire corpus in one Savant request** — no chunking, no embeddings, no
RAG — and returns a forensic audit:

- **Contradiction list** — statements weeks apart that cannot both be true
  (budget figures, deadlines, metrics, policies), both sides quoted with
  file + timestamp citations, flagged as *acknowledged change* vs
  *silent contradiction*.
- **Decision trace table** — every major decision with its full history:
  made, reversed, re-reversed, superseded.
- **Cross-file timeline** and **open commitments**, every item cited to
  source file, timestamp and speaker.

## Why this needs Savant's long context (and why RAG fails)

Contradictions live *between* documents. Retrieval only fetches chunks similar
to a query — but nobody knows to query "did the budget silently change from
$1.2M to $900k to $1.5M?" The February statement and the April statement are
each unremarkable alone; the finding is their relationship. A RAG system with
a 128k window physically cannot hold six months of meetings and compare every
number against every other number.

Savant's 4M-token context changes the architecture: **the whole corpus is the
prompt**. One request, the model reads everything in chronological order and
reasons across all of it. Our demo corpus is 60 transcripts / ~370k tokens,
and we have since run the same code path at 300 transcripts / 1.73M prompt
tokens in one request (see "Scale test" below) with no indexing pipeline, no
vector DB, and no retrieval misses. At Savant's pricing
($0.10 / 1M input tokens), auditing a year of company meetings costs cents.

This is exactly the judging criterion: *does the project depend on Savant
seeing a large context in one request, in a way a short-context model with
retrieval couldn't match?* Yes — remove the long context and the product
ceases to exist.

## How it works

```
transcripts/*.txt ──► concatenate with <<<FILE: name>>> markers
                  ──► ONE POST https://api.subq.ai/v1/chat/completions
                      model: subq-savant-1.4
                      system prompt: forensic-auditor instructions +
                      strict JSON schema, citations mandatory
                  ──► parse JSON ──► output/report.md + output/report.json
```

- Python 3, **standard library only** — nothing to install.
- OpenAI-compatible API; base URL configurable via `SUBQ_BASE_URL`
  (default `https://api.subq.ai/v1`, per docs.subq.ai), model via
  `SUBQ_MODEL` (default `subq-savant-1.4`).
- API key is read **only** from the `SUBQ_API_KEY` environment variable.
- `--dry-run` assembles the full prompt and prints file/character/token
  stats without calling the API.

## Demo

The repo ships a synthetic corpus so anyone can reproduce the demo:
`demo_data/` contains 60 fictional meeting transcripts of "Helios Robotics"
(Jan–Jun 2026, ~1.5 MB, ~370k tokens) generated deterministically by
`generate_demo_data.py`, with planted cross-file story arcs: a budget quoted
at five different values, a launch date slipping Jun 15 → Aug 15, a cloud
vendor switched three times, hiring policy reversing four times, a price
rise later denied, and a churn metric silently redefined.
`sample_report.md` shows the expected findings (hand-written sample, clearly
labelled — not API output).

```bash
# 1. See the assembled one-request prompt size, no API key needed
#    (demo_data/ ships in this repo; no generation step required)
python3 transcript_audit.py demo_data --dry-run

# 2. Real audit (get a key at https://console.subq.ai)
export SUBQ_API_KEY="your-key-here"
python3 transcript_audit.py demo_data --out-dir output
# → output/report.md  (human-readable, cited)
# → output/report.json (structured: timeline / contradictions / decisions)

# 3. Optional: regenerate the synthetic corpus (deterministic, fixed seed)
python3 generate_demo_data.py

# 4. Audit your own transcripts (any folder of .txt/.md with timestamps)
python3 transcript_audit.py /path/to/your/transcripts --out-dir output
```

## Scale test: 300 transcripts, 1.73M tokens, one request

On 2026-12-12 we scaled the demo corpus to **300 transcripts**
(7,365,030 characters) by setting `N_MEETINGS = 300` in
`generate_demo_data.py`, and audited it in **one Savant request**:

- **Prompt tokens: 1,734,647** (API-reported usage; ~43% of the 4M window),
  completion 30,889 tokens (20,883 reasoning), finish reason `stop`.
- **All 7 planted contradiction threads found**: Atlas budget, Atlas launch
  date, cloud vendor, robot pricing, churn metric, hiring headcount, and
  office/remote policy — plus 34 timeline events and 7 decision traces.
- Every citation in the report was verified programmatically against the
  corpus files (105/105 quotes found verbatim).
- Full report: [`output_scale300/report.md`](output_scale300/report.md).

Honest scope note: the 7 planted story arcs live in the first ~56 meetings
(Jan–Jun 2026); the remaining ~244 transcripts are routine filler extending
to 2028. So this is a needle-in-a-haystack result — the same findings survive
being buried in 5× more text — not a claim that all 300 files carry new plot.
The model itself flagged exactly that in its corpus summary.

## Use cases

- **Founders / chiefs of staff:** "What did we actually decide, and what
  quietly changed since?" across a year of leadership meetings.
- **Due diligence & compliance:** contradictory figures given to boards,
  investors or regulators, with receipts.
- **Journalism / research:** hundreds of interview transcripts; find where
  sources (or the same source over time) disagree.
- **Legal / HR investigations:** commitment and statement tracking with
  timestamped citations.

## Notes & limits

- Citations are only as good as the transcript timestamps; plain text with
  `[hh:mm:ss] Speaker:` lines works best.
- Token estimate in `--dry-run` is ~4 chars/token; the CLI warns if the
  assembled prompt would exceed Savant's 4M-token window.
- The demo data is entirely fictional. No real user data is included.
