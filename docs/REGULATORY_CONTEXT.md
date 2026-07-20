# Regulatory Context

Why software licensing contracts increasingly need clauses tied to four EU
digital regulations. Verified against EUR-Lex and legislative tracking
sources as of July 2026. Always check the primary source before relying on
a specific figure in a real negotiation.

## 1. Cyber Resilience Act (CRA) -- Regulation (EU) 2024/2847

- **Source:** https://eur-lex.europa.eu/eli/reg/2024/2847/oj/eng
- Published in the Official Journal: 20 November 2024. In force: 10 December 2024.
- **Staggered applicability:**
  - Vulnerability/incident reporting obligations (Art. 14): from **11 September 2026**
  - Essential requirements, conformity assessment, CE marking: from **11 December 2027**
- Contract relevance: a buyer needs a security-by-design warranty and a
  vulnerability-disclosure timeline from any vendor supplying a product
  with digital elements; a seller should expect to provide both.
- Penalties: up to €15M/2.5% (essential requirements), €10M/2% (other
  obligations), €5M/1% (misleading information to authorities).

## 2. NIS2 Directive -- Directive (EU) 2022/2555

- **Source:** https://eur-lex.europa.eu/eli/dir/2022/2555/oj
- A **directive**, not a regulation: binding only via each Member State's
  national transposition law. Transposition deadline: 17 October 2024.
- Contract relevance: Essential/Important Entities need audit rights and a
  fast incident-reporting commitment from key suppliers to manage their
  own supply-chain-risk obligations; expect this to be requested by
  critical-infrastructure customers as a matter of course.
- Penalties (Member-State minimum ceilings, some go higher): Essential
  Entities ≥ €10M/2%; Important Entities ≥ €7M/1.4%.

## 3. EU Data Act -- Regulation (EU) 2023/2854

- **Source:** https://eur-lex.europa.eu/eli/reg/2023/2854/oj
- In force: 11 January 2024.
- **Two separate deadlines** -- do not conflate them:
  - General applicability (data access, portability, third-party sharing,
    cloud switching): **12 September 2025**
  - Connected-product "access by design" obligation for newly placed
    products: **12 September 2026**
- Contract relevance: any SaaS contract handling industrial/operational
  data should already have data-access and portability clauses -- the
  general obligation has been in force since September 2025. The narrower
  design-for-access obligation is the one due September 2026.
- No EU-wide penalty cap (unlike GDPR) -- Member States set their own,
  with a Commission-recommended floor of ~€10M/2% for most violations,
  ~€1M/0.1% for B2G data-sharing violations.

## 4. EU AI Act -- Regulation (EU) 2024/1689

- **Source:** https://eur-lex.europa.eu/eli/reg/2024/1689/oj
- In force: 1 August 2024.
- Phase-in: prohibited practices + AI literacy (2 Feb 2025); GPAI model
  obligations + governance (2 Aug 2025); high-risk systems -- **originally**
  2 Aug 2026 (standalone, Annex III) / 2 Aug 2027 (embedded safety
  components, Annex I).
- **Time-sensitive:** a Digital Omnibus political agreement (6-13 May 2026)
  defers both high-risk deadlines: Annex III standalone systems to
  **2 December 2027**, Annex I embedded safety components to
  **2 August 2028**. Formal adoption/OJ publication was still pending as of
  this writing -- reconfirm before relying on either date in a contract
  negotiation.
- Contract relevance: a buyer of AI-enabled or critical-infrastructure
  software should require risk-tier disclosure and, for high-risk systems,
  documentation of training data, testing, and validation.
- Penalties: up to €35M/7% (prohibited practices), €15M/3% (high-risk and
  most other obligations), €7.5M/1% (misleading information). Not a flat
  6% -- a figure that circulates informally but doesn't match any tier in
  Article 99.

## Common citation errors this tool corrects

- Citing the CRA as "EU 2024/2599" (not a real citation; correct is
  2024/2847) or describing it as fully enforced since September 2024
  without the staggered dates.
- Citing the EU Data Act as "EU 2024/2897" (correct is 2023/2854) and
  treating "September 11, 2026 -- 2 months away" as an urgent, single
  deadline. In fact general applicability began September 2025 (already
  in force); the 2026 date is the narrower design obligation.
- Citing an "AI Act deadline: August 13, 2026" for documentation
  requirements -- this date does not correspond to any real AI Act
  milestone. The closest real date was the original 2 August 2026
  standalone high-risk deadline, itself since deferred by the 2026
  Digital Omnibus.
