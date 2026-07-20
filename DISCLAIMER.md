# Disclaimer

This repository is a **contract guidance tool**, not a legal drafting or
certification tool. Read this before acting on any output it produces.

## What this tool IS

- An interactive checklist generator for software licensing contract
  requirements, from both the buying and selling perspective.
- A source of **illustrative** sample contract language -- a starting draft
  to hand a legal reviewer, not vetted text to sign as-is.
- A reference for how CRA, NIS2, EU Data Act, and AI Act obligations
  typically show up as contract clauses.
- A structured negotiation framework (Require / Negotiate / Defer) to help
  teams prioritize where to spend negotiating capital.
- Practical, educational background on escrow mechanics (agents, deposits,
  release triggers).

## What this tool is NOT

- **Not** legal advice or a legal opinion.
- **Not** an automated compliance certification system.
- **Not** a guarantee of regulatory approval or negotiation outcome.
- **Not** a replacement for qualified legal counsel -- every sample clause
  and every "Require" classification needs review by counsel before it goes
  into a real agreement.
- **Not** a source of verified market statistics. See below.

## Two different kinds of claim in this tool -- don't conflate them

1. **Regulatory citations** (regulation numbers, dates, penalty figures in
   `regulatory_reference.py`) were checked against EUR-Lex and legislative
   tracking sources as of July 2026. These are the closest thing in this
   tool to a "verified fact," and even these should be reconfirmed for
   anything time-sensitive (see the AI Act Digital Omnibus note below).
2. **Market heuristics** (escrow cost ranges, adoption-rate claims like
   "critical-infrastructure buyers commonly expect escrow," negotiation
   cost-impact percentages) are commonly cited industry rules of thumb, not
   figures checked against a primary source. `escrow_management.py` and
   `negotiation_framework.py` label these explicitly wherever they appear.
   Confirm current numbers with an escrow agent or market data before using
   them in a real budget or negotiation.

## Required disclaimer text

Every generated report includes:

> This tool provides contract guidance only. All agreements must be
> reviewed by qualified legal counsel. Regulatory requirements vary by
> jurisdiction. This tool does not guarantee legal compliance.

## Currency of regulatory content

Regulatory content in `contract_reference/regulatory_reference.py` was
checked against EUR-Lex and legislative tracking sources as of July 2026,
including the 2026 Digital Omnibus deferral of AI Act high-risk deadlines
(a political agreement, not yet formally adopted as of this writing --
reconfirm status before relying on it). EU digital regulation is under
active amendment. Re-verify dates, citations, and penalty figures before
relying on them for a real filing, negotiation, or contractual
representation.
