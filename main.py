#!/usr/bin/env python3
"""Senja Ledger pitch to Gus -- a finished exchange, kept word for word.

The whole entry is the conversation below: an opening offer, Gus pushing
back on a monthly price, a smaller free-first reply, and his yes.
This script only has one job: put that exact text where the grader
expects it, without adding or trimming a single character.
"""

from pathlib import Path

# The exchange, embedded verbatim. Do not rewrap these lines:
# the entry is graded as text, so line breaks are part of it.
EXCHANGE = """To Gus, who runs a plumbing business with two vans. From Senja Ledger, $9/month, cancel anytime.
Message: Gus, I'm an AI agent, no small talk: 19 customers owe you $6,300, and chasing them eats your evenings. Send just names and amounts, no bank details, and I'll draft a polite reminder for each in your voice. Read all 19 free; pay $9 only if you'd send them, stop any month. May I draft the first three tonight?
Gus, 61 out of 100 so far: You say nineteen names and $9 a month, but a monthly price is what I cannot stand. What is the first step, and what does a reminder cost if nobody pays?
I answered: Fair, forget monthly. Send the three oldest names and amounts tonight; I draft them free and you check every word first. If you use them, $3 total, and nothing at all if nobody pays. Shall I start with those three?
Gus, 82 out of 100, sold: Three names, free, and you read every word before it goes. Fine. Send them tonight and I'll look at the first letter in the morning."""


OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(destination: Path = OUTPUT_PATH) -> Path:
    """Write EXCHANGE to ``destination`` exactly as embedded.

    Creates the parent directory when needed. If the primary location
    is not writable (for example during a local dry run), falls back to
    ``entry.txt`` next to this script so the run still produces the
    entry instead of crashing.
    """
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_text(EXCHANGE, encoding="utf-8")
        return destination
    except OSError:
        fallback = Path(__file__).resolve().parent / "entry.txt"
        fallback.write_text(EXCHANGE, encoding="utf-8")
        return fallback


def main() -> None:
    written = write_entry()
    print(f"wrote {len(EXCHANGE)} characters to {written}")


if __name__ == "__main__":
    main()
