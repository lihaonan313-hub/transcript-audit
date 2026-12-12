#!/usr/bin/env python3
"""
Transcript Audit — audit hundreds of meeting/interview transcripts in ONE
SubQ Savant long-context request. No chunking, no RAG, no embeddings.

Why one request? Contradictions, reversed decisions and slipped deadlines
live *between* documents. Retrieval can only fetch chunks similar to a query;
it cannot notice that the budget approved in January is not the budget quoted
in April, because nobody knew to ask. Savant's 4M-token context lets the
model read the entire corpus at once and reason across all of it.

Stdlib only. API key comes from the SUBQ_API_KEY environment variable only.

Usage:
    python3 transcript_audit.py demo_data --dry-run
    SUBQ_API_KEY=... python3 transcript_audit.py demo_data --out-dir output
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import urllib.error
import urllib.request
from pathlib import Path

DEFAULT_BASE_URL = "https://api.subq.ai/v1"  # verified against docs.subq.ai
DEFAULT_MODEL = "subq-savant-1.4"
CONTEXT_LIMIT_TOKENS = 4_000_000

SYSTEM_PROMPT = """You are a forensic document auditor. You will be given the COMPLETE
corpus of meeting/interview transcripts, concatenated in chronological order.
Each file is wrapped in markers like:

<<<FILE: meeting_001_2026-01-05_weekly-sync.txt>>>
... transcript with [hh:mm:ss] timestamps and speaker names ...
<<<END FILE: meeting_001_2026-01-05_weekly-sync.txt>>>

Read ALL of it. Your job is cross-document reasoning that is impossible from
any single file: find where statements made weeks or months apart disagree,
where decisions were reversed, and where commitments quietly changed.

Rules:
- Every finding MUST cite its sources as {"file": "<filename>", "timestamp":
  "[hh:mm:ss]", "speaker": "<name>", "quote": "<short verbatim quote>"}.
- Never invent a citation. If you cannot point to file + timestamp, drop it.
- A contradiction requires two (or more) statements that cannot both be true
  (different budget figures, different deadlines, reversed vendor/decision,
  conflicting metrics or policies). Quote both sides.
- Distinguish an explicit, acknowledged change ("we are moving the date
  because...") from a silent contradiction (the number simply changed).
  Flag silent ones with "acknowledged": false — those are the audit findings.
- Prefer completeness on contradictions/decisions over generic summarising.

Respond with ONLY a JSON object (no markdown fences) of this shape:
{
  "corpus_summary": "2-4 sentences: what this corpus is, timespan, main threads",
  "timeline": [
    {"date": "YYYY-MM-DD", "event": "...", "citation": {file,timestamp,speaker,quote}}
  ],
  "contradictions": [
    {"topic": "...", "severity": "high|medium|low", "acknowledged": true/false,
     "statements": [ {citation...}, {citation...} ],
     "analysis": "why these cannot both be true / what changed"}
  ],
  "decisions": [
    {"decision": "...", "status": "standing|reversed|superseded|unclear",
     "history": [ {"date": "YYYY-MM-DD", "what_happened": "...", "citation": {...}} ]}
  ],
  "open_commitments": [
    {"commitment": "...", "owner": "...", "due": "...", "citation": {...}}
  ]
}
"""

USER_TEMPLATE = """Audit the following {n_files} transcripts ({total_chars} characters total).
They are in chronological order. Produce the JSON audit described in the
system prompt: cross-file timeline, contradiction list with both sides cited,
decision trace table with full history, and open commitments.

{corpus}
"""


def estimate_tokens(text: str) -> int:
    """Rough estimate: ~4 chars/token for English transcripts."""
    return max(1, len(text) // 4)


def load_corpus(input_dir: Path) -> list[tuple[str, str]]:
    files = sorted(
        p for p in input_dir.rglob("*")
        if p.is_file() and p.suffix.lower() in {".txt", ".md"}
    )
    if not files:
        raise SystemExit(f"No .txt/.md transcripts found in {input_dir}")
    corpus = []
    for p in files:
        text = p.read_text(encoding="utf-8", errors="replace")
        corpus.append((p.name, text))
    return corpus


def assemble_prompt(corpus: list[tuple[str, str]]) -> tuple[str, str]:
    parts = []
    total_chars = 0
    for name, text in corpus:
        total_chars += len(text)
        parts.append(f"<<<FILE: {name}>>>\n{text.rstrip()}\n<<<END FILE: {name}>>>")
    user = USER_TEMPLATE.format(
        n_files=len(corpus), total_chars=total_chars, corpus="\n\n".join(parts)
    )
    return SYSTEM_PROMPT, user


def call_savant(base_url: str, model: str, api_key: str,
                system: str, user: str, timeout: int) -> dict:
    """One OpenAI-compatible Chat Completions request with the whole corpus."""
    payload = {
        "model": model,
        "messages": [
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
    }
    req = urllib.request.Request(
        base_url.rstrip("/") + "/chat/completions",
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "Authorization": f"Bearer {api_key}",
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        body = e.read().decode("utf-8", errors="replace")[:2000]
        raise SystemExit(f"SubQ API error HTTP {e.code}: {body}") from e
    except urllib.error.URLError as e:
        raise SystemExit(f"Could not reach SubQ API at {base_url}: {e.reason}") from e


def parse_audit(content: str) -> dict:
    """Parse the model's JSON, tolerating stray markdown fences."""
    text = content.strip()
    if text.startswith("```"):
        text = text.strip("`")
        if text.lower().startswith("json"):
            text = text[4:]
        text = text.strip()
    try:
        return json.loads(text)
    except json.JSONDecodeError:
        start, end = text.find("{"), text.rfind("}")
        if start != -1 and end > start:
            return json.loads(text[start:end + 1])
        raise SystemExit("Model did not return parseable JSON. Raw output saved.")


def cite(c: dict | None) -> str:
    if not c:
        return "—"
    bits = [c.get("file", "?")]
    if c.get("timestamp"):
        bits.append(str(c["timestamp"]))
    if c.get("speaker"):
        bits.append(str(c["speaker"]))
    out = " · ".join(bits)
    if c.get("quote"):
        out += f' — "{c["quote"]}"'
    return out


def esc(s: object) -> str:
    return str(s).replace("|", "\\|").replace("\n", " ")


def render_markdown(audit: dict, meta: dict) -> str:
    lines = [
        "# Transcript Audit Report",
        "",
        f"- Corpus: **{meta['n_files']} transcripts**, "
        f"{meta['total_chars']:,} characters, "
        f"~{meta['est_tokens']:,} estimated input tokens",
        f"- Model: `{meta['model']}` via `{meta['base_url']}` — "
        "**one request, whole corpus, no RAG chunking**",
        "",
        "## Corpus summary",
        "",
        audit.get("corpus_summary", "—"),
        "",
        "## Contradictions (cross-file)",
        "",
    ]
    contradictions = audit.get("contradictions", [])
    if not contradictions:
        lines.append("_None reported._")
    for i, c in enumerate(contradictions, 1):
        ack = "acknowledged change" if c.get("acknowledged") else "**silent contradiction**"
        lines += [
            f"### {i}. {c.get('topic', 'Untitled')} "
            f"[{c.get('severity', '?')} · {ack}]",
            "",
        ]
        for s in c.get("statements", []):
            lines.append(f"- {cite(s)}")
        if c.get("analysis"):
            lines += ["", c["analysis"]]
        lines.append("")

    lines += ["## Decision trace", "",
              "| Decision | Status | History (cited) |",
              "|---|---|---|"]
    for d in audit.get("decisions", []):
        hist = "<br>".join(
            f"{h.get('date', '?')}: {esc(h.get('what_happened', ''))} "
            f"({esc(cite(h.get('citation')))})"
            for h in d.get("history", [])
        )
        lines.append(f"| {esc(d.get('decision', ''))} | {esc(d.get('status', ''))} | {hist} |")

    lines += ["", "## Timeline", "",
              "| Date | Event | Citation |", "|---|---|---|"]
    for t in audit.get("timeline", []):
        lines.append(
            f"| {esc(t.get('date', ''))} | {esc(t.get('event', ''))} "
            f"| {esc(cite(t.get('citation')))} |"
        )

    lines += ["", "## Open commitments", "",
              "| Commitment | Owner | Due | Citation |",
              "|---|---|---|---|"]
    for o in audit.get("open_commitments", []):
        lines.append(
            f"| {esc(o.get('commitment', ''))} | {esc(o.get('owner', ''))} "
            f"| {esc(o.get('due', ''))} | {esc(cite(o.get('citation')))} |"
        )
    lines.append("")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[1])
    ap.add_argument("input_dir", type=Path, help="Folder of .txt/.md transcripts")
    ap.add_argument("--out-dir", type=Path, default=Path("output"))
    ap.add_argument("--model", default=os.environ.get("SUBQ_MODEL", DEFAULT_MODEL))
    ap.add_argument("--base-url",
                    default=os.environ.get("SUBQ_BASE_URL", DEFAULT_BASE_URL),
                    help="OpenAI-compatible base URL (env: SUBQ_BASE_URL)")
    ap.add_argument("--timeout", type=int, default=1200,
                    help="HTTP timeout seconds (long-context reasoning is slow)")
    ap.add_argument("--dry-run", action="store_true",
                    help="Assemble the prompt and print stats; do not call the API")
    ap.add_argument("--save-prompt", type=Path, default=None,
                    help="Also write the assembled user prompt to this file")
    args = ap.parse_args(argv)

    corpus = load_corpus(args.input_dir)
    system, user = assemble_prompt(corpus)
    total_chars = sum(len(t) for _, t in corpus)
    est = estimate_tokens(system + user)
    meta = {"n_files": len(corpus), "total_chars": total_chars,
            "est_tokens": est, "model": args.model, "base_url": args.base_url}

    print(f"Transcripts : {len(corpus)} files, {total_chars:,} characters")
    print(f"Prompt      : ~{est:,} estimated tokens "
          f"({est / CONTEXT_LIMIT_TOKENS:.1%} of Savant's 4M context)")
    print(f"Model       : {args.model} @ {args.base_url}")
    if est > CONTEXT_LIMIT_TOKENS:
        print("WARNING: estimated prompt exceeds the 4M-token context window.",
              file=sys.stderr)

    if args.save_prompt:
        args.save_prompt.write_text(user, encoding="utf-8")
        print(f"Prompt saved: {args.save_prompt}")

    if args.dry_run:
        print("\n--- system prompt (first 600 chars) ---")
        print(system[:600] + " ...")
        print("\n--- user prompt head ---")
        print(user[:800] + " ...")
        print("\n--- user prompt tail ---")
        print("... " + user[-400:])
        print("\nDry run OK. Set SUBQ_API_KEY and re-run without --dry-run "
              "to send ONE request with the entire corpus.")
        return 0

    api_key = os.environ.get("SUBQ_API_KEY")
    if not api_key:
        raise SystemExit("SUBQ_API_KEY env var is not set. "
                         "Get a key at https://console.subq.ai and export it; "
                         "never hard-code it.")

    print(f"\nSending ONE request with all {len(corpus)} transcripts ...")
    response = call_savant(args.base_url, args.model, api_key,
                           system, user, args.timeout)
    try:
        content = response["choices"][0]["message"]["content"]
    except (KeyError, IndexError, TypeError) as e:
        raise SystemExit(f"Unexpected API response shape: {e}\n"
                         f"{json.dumps(response)[:2000]}") from e

    args.out_dir.mkdir(parents=True, exist_ok=True)
    try:
        audit = parse_audit(content)
    except SystemExit:
        (args.out_dir / "raw_response.txt").write_text(content, encoding="utf-8")
        raise
    audit["_meta"] = {**meta, "usage": response.get("usage")}

    (args.out_dir / "report.json").write_text(
        json.dumps(audit, indent=2, ensure_ascii=False), encoding="utf-8")
    (args.out_dir / "report.md").write_text(
        render_markdown(audit, meta), encoding="utf-8")
    print(f"Wrote {args.out_dir / 'report.md'} and {args.out_dir / 'report.json'}")
    print(f"Contradictions found: {len(audit.get('contradictions', []))} · "
          f"Decisions traced: {len(audit.get('decisions', []))} · "
          f"Timeline events: {len(audit.get('timeline', []))}")
    if response.get("usage"):
        print(f"API usage: {response['usage']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
