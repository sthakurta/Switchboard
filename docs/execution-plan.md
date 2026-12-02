# Execution plan

Decision owners, milestones and proposed release criteria · 2 December 2026

## Before the first paid booking

The CEO owns the investment case. The head of marketplace owns both sides of each delivery cell and reports fill including unsuccessful requests. The head of engineering owns delivery evidence. The controller owns settlement, reconciliations and the definition of financial KPIs. An independent risk lead has veto authority over principal trades and delivery exceptions. At pilot scale, founders may cover several operating roles. The person authorizing inventory risk cannot also approve exceptions or release cash.

Use the first weeks to obtain supplier authorizations, payment arrangements, benchmark access and buyer approval. The financial model's M1 begins with the first paid concierge trade. Use the initial equity tranche for preparation, cap prelaunch commitments at $0.5m, and subtract actual prelaunch burn from the equity buffer when reforecasting. A live booking can be run manually against the same contract, evidence and ledger schema that software will later enforce.

| Timing | Owner | Work and deliverable | Release decision |
|---|---|---|---|
| Prelaunch, weeks 1–2 | Founders, counsel, controller | Interview buyers on recent failed procurements. Gather site calendars and redacted sample bills. Secure written rights to quote and meter. Document who contracts with whom, cash flow, tax responsibility, liability caps, insurance, access controls and export screening. | Approve the first trade only with one named buyer, eligible seller, signed order, working acceptance test, approved payment path and replacement/refund terms. |
| Launch M1–3 | Marketplace lead + solutions engineering | Run a staffed request-for-quote (RFQ) desk, start with one topology. Benchmark two sites, perform a real provisioning and invoice cycle, and complete a simulated provider outage. Log every unfilled or declined request. | Pilot targets: 5 paying buyers, 3 contracted independent suppliers, 10 completed paid lots, ≥2 buyers reordering, and a completed credit or simulated credit reconciled to the cent. Missing overlap → revise the cell and repeat. |
| M4–6 | CTO + controller | Release self-serve RFQ, private time-limited holds, audit log, signed metering, reconciliation and purchase-order export. Automate the two highest-volume supplier adapters. Prove recovery from duplicate, delayed and missing events. | For expansion tranche: ≥30 completed lots over ≥8 weeks, ≥40% 60-day repeat among ≥10 eligible buyers, ≥60% competitive quote coverage among ≥30 valid RFQs, ≥95% on-time accepted starts, and positive direct contribution on repeat orders. |
| M7–12 | Head of supply + sales lead | Add US sites in adjacent cells where recorded requests went unfilled. Implement credit limits, vendor reviews, SSO and account-level spend controls. Measure acquisition costs by channel. | Plan to end Y1 at 24 paying buyers. Approve annual hiring against signed volumes, referenceable renewals and cash runway. Continue agency trading if under target and economics support it. |
| Y2 | COO + independent risk lead | Scale integrations and support rotations. Backtest proposed firm bids using historical fills including failed requests. Quote in shadow for at least 90 days with timestamped bids and offers, realistic expiry and no hindsight. Secure independent facility term sheet and legal review. | Before $35m scale tranche: ≥3 consecutive months positive aggregate direct contribution, ≥2 cells meeting the M6 depth and reliability gates, credible CAC payback ≤12 months on mature cohorts, and reviewed downside liquidity. Principal also needs the separate gates below. |
| Y3 | Risk committee + CFO | Open a tightly capped principal pilot only in approved cells. Label house quotes and independently replay agency rankings. Test short-dated blocks first. Evaluate one new legal corridor on buyer demand. | Finance model assumes 5% principal GMV in Y3. Move more slowly whenever the risk limits bind. Approve each new jurisdiction and GPU class separately. |
| Y4–5 | CEO + board | Increase allocation only where cohorts retain spend, supplier concentration falls and claims stay within provisions. Build policy-based rebooking and enterprise procurement integrations. | Compare actual operating leverage with the Y5 profit case quarterly. Release workload-level or inference investment only with separate validated economics and an accountable product owner. |

## First orders and engineering sequence

- **First order.** Use a known workload and a fixed start. Obtain a comparable direct quote including staging, storage, fabric and egress. Place an expiring supplier hold, record buyer acceptance and check credentials before releasing access. Run a readiness test, sample signed availability, settle against a sample invoice and interview both signatories. Save baseline evidence with consent. Repeat on a second independent site with the same workload where the buyer permits.
- **First failure.** Disable one node in an agreed exercise before buyer workload starts. Measure detection, decision, buyer notification, credit computation and time to obtain a compliant replacement. A failed site-wide reservation can invalidate the whole connected cluster. Require human approval before moving data or changing site. Document which party pays staging and extra compute.
- **First integrations.** Build RFQ, hold, contract and ledger primitives internally. Buy identity verification, sanctions screening data, payments and cloud observability when appropriate. Use supplier-native schedulers and credentials. Build one reference adapter against a real operator and a second independent adapter before declaring a common abstraction. Manual desks must write to the same system of record.
- **First repeat.** Ask finance to approve and reconcile without founder assistance. Measure support hours per order, time to purchase approval and any work still performed by the buyer. Automate the highest-cost repeated step, then rerun the same experiment.
- **First larger account.** Obtain a rolling volume forecast, approved sites, and a procurement agreement linked to the buyer's cost centers. Forecasts reserve no inventory. Count booked exposure only after dated binding commitments. Sell an annual subscription only when its procurement workflow justifies a separate budget.

## Release scorecard

| Signal | Definition and decision use |
|---|---|
| Competitive coverage | Valid RFQs receiving ≥2 independent, eligible, firm offers before deadline / all valid RFQs. Multiple resellers of the same cluster count once. Inspect by region, topology and start week. |
| Fill | Accepted reservations / all valid RFQs. Separately report confirmed hours / requested hours. Track withdrawals, no quotes, budget failures and direct-provider wins. |
| Verified start | Reservations passing the full-cluster acceptance test by contracted start / all reservations due to start. Record outages and exceptions using the original denominator. |
| Repeat and retention | Count buyers with a second distinct paid order within 60 days / buyers whose first order was at least 60 days ago. Also track retained paid GMV by quarterly cohort, excluding credits and affiliates. |
| Delivered economics | Buyer all-in cost per successful representative job including data movement, engineering effort, interruption and reruns. Compare with a contemporaneous buyer-approved alternative. Record failed jobs and unattributable differences. |
| Contribution | Agency fee or principal spread plus assigned subscription revenue, less payment, variable service, disputes, incentives and credit losses. Publish transaction-only margin alongside bundled margin. |
| Concentration and support | Report top buyer and supplier shares, common upstream site exposure, manual minutes/order, claims as a percentage of GMV and time to reconcile. Escalate rising claims before increasing volume. |

**Decision cadence.** Review incidents and unmatched windows daily, cell economics weekly and cohort retention monthly. CFO publishes a rolling 13-week cash forecast including matched and unmatched commitments. The board reviews each tranche, legal corridor and material risk-limit change. Thresholds are proposed operating criteria for pilots, separate from contracted SLAs.

## Principal desk mandate

No house bid during the agency pilot. Before launch require written authority to resell named service windows, independent pricing and conflict controls, documented physical settlement, lender eligibility verified on sample invoices, stressed cash cover and an enforceable supplier remedy. Use the cap and collateral assumptions in the [capital model](capital-model.md) as upper bounds. A credit facility finances eligible receivables only after they exist.

During the first 90 live days use the lower of the finance limits and these proposed pilot limits: max seven days per block, $100k unallocated purchase cost, $50k unsecured exposure to any buyer and no more than 25% of the approved desk loss budget at any one site. The board sets a funded loss budget before the first bid. If too few independent sites satisfy the concentration limit, stay in agency mode. The risk lead marks every unsold block daily at an executable net bid, or zero at expiry. Show unfilled and loss-making quotes in the record. Never infer a liquid exit from a published rental index.

Halt new principal bids on breached limits, unreconciled collateral, loss of verified selling rights, stale inventory or unresolved material delivery fraud. Replay a simultaneous price decline, one site outage, lower sell-through and buyer payment delay before increasing limits. CFO and risk lead jointly approve resumption. A $100k outstanding block can lose its full value even when the last observed hourly price was stable. Never scale the book just to hit GMV targets.

## Risks, owners and responses

| Exposure | Early evidence | Owner and action |
|---|---|---|
| Adverse selection or ghost supply | Repeated expiring offers, asset IDs reused across operators, clusters fail under load | Supply lead quarantines lots, tests independent rights and live capacity, removes repeat offenders. |
| Buyer cannot move | Long staging time, security veto or cloud credit makes direct route cheaper | Solutions lead qualifies data gravity and procurement constraints before issuing the next RFQ. |
| Supplier departs with buyer | Strong first delivery followed by loss of ordering activity | Commercial lead tests fixed procurement fees and multi-provider value. Reforecast take rate using actual repeat transactions. |
| Price compression or new chips | Bids clear below acquisition cost or older class loses coverage | Risk lead shortens maturity, reduces bid size, and retires the cell. No cross-chip substitution without benchmark and consent. |
| Principal and agent conflict | House quotes win despite poorer all-in terms | Independent reviewer compares signed eligible offers with award rule and discloses role. Suspend house quoting during investigation. |
| Credit and payment | Late collections, rejected invoices or reserve requirements rise | CFO uses deposits or tighter limits under the approved payments arrangement and reduces principal allocations. |
| Data rights and security | Unexpected subprocessors, location drift or buyer artifacts in telemetry | Security lead revokes access and follows incident terms. Keep job data in buyer/supplier plane. Test deletion, least privilege and audit evidence. |
| Regulatory or tax classification | New export rules, buyer changes control, proposed transfer or cash settlement | Counsel rechecks beneficial owners, end use, users, location, tax, agency and payment rules. Block pending eligibility review. |
| Provider-wide outage | Several nominal sellers share a facility, grid or upstream network | SRE tracks common dependencies, tests standby sites, and prices uncovered SLA exposure. |
| Market manipulation or disclosure | Related parties repeatedly quote against each other or identifiable prices leak | Marketplace lead screens affiliations, restricts private data and pauses suspect participants. No public benchmark until independent governance review. |

## First governance deliverables

By day 30 maintain an executed pilot contract pack, accountable contact at each provider, buyer requirement register, signed lot schema, verified test report, sample remittance, failure playbook and cohort scorecard. Before expanding jurisdictions obtain counsel's written opinion on export/end-use controls, remote access, data location, taxation, privacy, payment flows, competition and physical vs financial contracting. Before principal trading appoint an independent risk owner, document desk conflicts and loss authority, confirm insurer exclusions and obtain board approval for the book and the committed financing arrangement. Governance effort and time are operating costs in the capital plan.
