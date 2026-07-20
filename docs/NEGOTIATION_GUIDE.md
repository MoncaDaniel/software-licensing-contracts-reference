# Negotiation Guide

How to use the Require / Negotiate / Defer output from
`negotiation_framework.py` in an actual negotiation. Educational
background, not legal advice.

## The three buckets

- **Require** -- clauses tied to a live regulatory obligation or a
  business-critical risk (e.g. escrow for critical infrastructure,
  security-by-design warranty). Treat counterparty refusal as a deal-level
  issue, not a drafting detail to smooth over.
- **Negotiate** -- worth pushing for, but a reasonable compromise on scope,
  timeline, or cost-sharing may be acceptable. This is where most real
  back-and-forth happens (e.g. incident-reporting timeline: 24h vs 72h;
  who pays escrow fees).
- **Defer** -- lower-priority items where accepting the counterparty's
  default language is usually fine. Spending negotiation capital here
  trades off against the Require items that actually matter.

## Tactics when a counterparty resists a "Require" item

1. Point to the underlying regulation or risk driver, not just internal
   policy -- "this is what CRA Art. 13-14 requires" lands differently than
   "this is our standard."
2. Reference what comparable counterparties in the same industry typically
   accept, where you have that visibility.
3. Offer to split a cost-bearing item (escrow fees are the most common
   example) rather than dropping the clause.
4. Propose a compromise on scope or timeline before abandoning the clause
   entirely (e.g. a longer disclosure window in exchange for broader
   coverage).
5. For truly critical items, be prepared to walk away -- know your
   alternatives before you're in the room, not during it.

## Cost impact (heuristics, not verified figures)

See [DISCLAIMER.md](../DISCLAIMER.md) for why these are labeled
heuristics rather than facts:

- Escrow: roughly +$5K-20K/year per software product
- Longer support duration: roughly +10-20% on license/subscription cost
- Audit rights: typically absorbed by the party granting them, no direct fee
- CRA / NIS2 / Data Act baseline compliance: generally not a negotiable
  line item -- it's a legal floor, not a premium feature to price in

## A note on "Strategic Flag" items

Items like SaaS-for-critical-infrastructure aren't things you negotiate
clause-by-clause -- they're business decisions to validate *before*
drafting starts. Bringing a strategic mismatch into contract negotiation
(rather than resolving it at the deal-shape stage) usually costs more time
than it saves.
