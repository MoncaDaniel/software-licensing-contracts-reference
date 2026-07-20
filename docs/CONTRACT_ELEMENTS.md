# Contract Elements Glossary

Plain-English reference for the clause categories this tool generates.
Educational background, not legal advice -- see [DISCLAIMER.md](../DISCLAIMER.md).

## Standard clauses

- **License Grant** -- defines what the licensee may and may not do with
  the software (use, modify, redistribute, reverse engineer).
- **Support Duration** -- how long the vendor/seller commits to
  maintaining and patching the software after purchase.
- **Update Cadence** -- how frequently feature and security updates are
  released, relevant for subscription/on-premises models.
- **Source Code Escrow** -- an independent third party holds a copy of the
  source code, build scripts, and documentation, released to the licensee
  only if defined trigger events occur (bankruptcy, breach, abandonment).
  See [docs/USAGE_GUIDE.md](USAGE_GUIDE.md) and `escrow_management.py`.

## CRA-driven clauses (Regulation (EU) 2024/2847)

- **Security-by-Design Warranty** -- the vendor warrants the product was
  designed with cybersecurity considered from the start, not bolted on
  later.
- **Vulnerability Disclosure Timeline** -- a committed timeline for
  disclosing and remediating vulnerabilities, tying into CRA's Art. 14
  reporting duties (applicable from 11 Sept 2026).

## NIS2-driven clauses (Directive (EU) 2022/2555)

- **Audit Rights** -- the customer (or their regulator) can audit the
  vendor's/seller's relevant security controls -- a common expectation for
  suppliers into NIS2-regulated Essential/Important Entities.
- **Incident Reporting (72-hour)** -- a committed incident-notification
  timeline that lets the customer meet its own NIS2 reporting duties.
- **Third-Party Beneficiary (Sub-operator)** -- extends audit rights to a
  customer's own downstream regulated operators, relevant in multi-tier
  supply chains.

## EU Data Act-driven clauses (Regulation (EU) 2023/2854)

- **Data Access Rights** -- the customer can request and receive the
  industrial/operational data generated through their use of the product.
- **Data Portability (Standard Format)** -- that data must be exportable
  in a non-proprietary, machine-readable format.
- **Data Residency** -- where the data is stored, often required to be
  within a specific jurisdiction (commonly the EU) for regulated customers.

## AI Act-driven clauses (Regulation (EU) 2024/1689)

- **High-Risk AI Disclosure** -- the vendor discloses whether the product
  includes AI and its good-faith risk-tier classification.
- **AI Documentation (Training Data, Testing)** -- for high-risk systems,
  documentation of training data sources, testing methodology, and known
  limitations.

## Strategic flags

Not clauses to negotiate -- business decisions to validate before drafting
begins:

- **Model Suitability** -- whether the chosen licensing model (Perpetual /
  SaaS / Subscription) is a realistic fit for the target customer segment.
  SaaS for critical-infrastructure customers is the most common red flag
  this tool surfaces (see README "Design decisions worth knowing about").
