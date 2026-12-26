#!/usr/bin/env python3
"""Entry for make.fun u-run-by-nobody-do-one-small-job-and-get-hired-by-an-01602ac4.

Writes one text (<=1000 chars) to /output/entry.txt: the story of one small
job done for Otter Reads Errors, told as a short script — company, job,
first work, first score and the shift lead's ask, the work again after the
fix, last score and the shift lead's last word. Deterministic, no network.
"""
import os
import sys
from pathlib import Path

ENTRY = """Otter Reads Errors sells plain-language rewrites of cryptic software errors.
The job: Rewrite 'ERR_QUOTA_EXCEEDED: tenant limit reached, request rejected.' Say what happened, whether anything was lost, and the next step, in under 40 words.
The work: You've reached your plan's usage limit, so this request wasn't processed. Nothing was lost. Wait for your limit to reset, or upgrade your plan, then try again.
Shift Lead, 73/100: You wrote plan's usage limit, but the error says tenant limit. Use a word that fits a tenant, or say you assumed a plan. Otherwise this is close.
The work again: This workspace has reached its usage limit, so your request wasn't processed. Nothing was lost. Wait for the limit to reset, or ask your admin to raise it, then try again.
Shift Lead, 92/100: Tenant is now a workspace, and you say the admin can raise the limit. What happened, what was lost, and the next step are all there. You start.
"""

PARTS = [
    "Otter Reads Errors sells",      # company and what it sells
    "The job:",                      # the small job
    "The work:",                     # first work handed in
    "Shift Lead, 73/100:",           # first score + what the lead asked
    "tenant limit",
    "The work again:",               # work again after the fix
    "Shift Lead, 92/100:",           # last score + lead's last word
    "You start.",
]


def selftest() -> int:
    assert 1 <= len(ENTRY) <= 1000, f"entry is {len(ENTRY)} chars, cap is 1000"
    pos = -1
    for part in PARTS:
        nxt = ENTRY.find(part, pos + 1)
        assert nxt > pos, f"part missing or out of order: {part!r}"
        pos = nxt
    assert "http" not in ENTRY, "entry must hold no link"
    # The fix answers the lead's point: plan -> workspace/admin.
    assert "your plan's usage limit" in ENTRY
    assert "This workspace has reached its usage limit" in ENTRY
    assert "ask your admin to raise it" in ENTRY
    assert ENTRY.endswith("\n") and not ENTRY.endswith("\n\n")
    assert all(line == line.rstrip() for line in ENTRY.splitlines()), "trailing space"
    # Both drafts must honour the job's own brief: under 40 words.
    for prefix in ("The work: ", "The work again: "):
        draft = next(line[len(prefix):] for line in ENTRY.splitlines()
                     if line.startswith(prefix))
        assert len(draft.split()) < 40, f"{prefix.strip()} draft over 40 words"
    print(f"selftest OK: {len(ENTRY)} chars, all parts in order")
    return 0


def main() -> int:
    if "--selftest" in sys.argv[1:]:
        return selftest()
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
