# Switchboard business plan

Investor discussion draft · 4 December 2026 · USD unless noted

## Executive overview

Switchboard is an Australian-founded company building a marketplace for AI compute. It will source capacity from qualified providers, turn customer requirements into comparable binding offers, verify delivery and reconcile the commercial outcome. Its initial users are Australian AI infrastructure teams that need recurring GPU capacity for fine-tuning, training or batch jobs. Its initial suppliers are Australian cloud and cluster operators with verified rights to sell available capacity.

Switchboard will establish an Australian market, enter selected APAC markets where customer and supplier commitments overlap, and enter the US after proving repeatable fulfillment. The base model assumes agency transactions. It forecasts Year 5 gross merchandise value of $456m and cash operating profit of $0.54m, conditional on 290 average active buyers across three broad regions. The proposed funding is $70m in staged equity. This is a forecast and funding request, not evidence of contracted demand or committed capital. See the [financial plan](apac-financial-model.md) for full assumptions and sensitivity.

## Customer and problem

AI teams buy computing through hyperscalers, specialist clouds, brokers and direct long-term contracts. Their choices differ in hardware, location, networking, capacity dates, support, data-transfer cost and procurement terms. For a time-sensitive job, a GPU rate alone is insufficient to establish whether an offer can complete the work. Customers with existing cloud commitments may also face a high effective switching cost. Suppliers face the opposite problem when their commissioned clusters have gaps between reservations and their sales teams cannot find suitable demand.

The first buyer is a head of AI infrastructure or platform engineering at an AI-native company, enterprise ML team or managed AI provider with an approved budget and an upcoming workload. The technical buyer evaluates readiness and runtime. Procurement approves the supplier and contract. Security and legal approve access, data handling and location. The first supplier is an independent operator of a powered, connected and supported Australian cluster, with written authority to sell it and an accountable operations team.

## Offering and commercial workflow

1. A customer provides a workload description, dates, hardware and fabric requirements, permitted sites, budget and data-handling constraints. Switchboard estimates transfer and onboarding costs alongside the capacity price.
2. Qualified suppliers submit expiring quotes for the entire requested cluster. Each quote states site, configuration, rate, available dates, delivery terms, remedies, taxes and ancillary charges. Switchboard records no-bids as well as offers.
3. After the customer selects a quote, the parties sign the applicable order, the supplier reserves the capacity and Switchboard verifies the configuration, connectivity and acceptance criteria. Customer idle time during a verified reservation is billable under the contract.
4. Switchboard records availability and agreed outages, resolves discrepancies and reconciles fees and supplier proceeds. Its first contracts require clear counterparty identity, fees, payment responsibilities and dispute escalation.
5. A repeat customer can reuse its procurement policy and workload definition. Later releases can support automated supplier connections, hand-back of unused windows and a separately priced delivery assurance product.

The MVP is a human-operated procurement desk backed by a structured record of quotes, contracts, acceptance results and billing. Software should automate repeated operations after two independent suppliers have completed the same workflow. Customer workload data stays in the customer or supplier execution environment unless a separate contract permits otherwise.

## Pricing and unit economics

The modeled agency fee is 8% of verified delivered compute value, included in the buyer's quoted compute price, subject to commercial validation. For a $100,000 eligible order, the fee is $8,000 and the supplier receives $92,000 before agreed adjustments. Using the financial model's 1.35% variable cost assumption, contribution is $6,650 before fixed costs. Subsequent credits and taxes follow the signed order. Enterprise subscriptions are modeled separately and must be justified by a real buyer budget. Principal spreads, asset ownership, lending and guarantee premiums are excluded from the base model.

A $100,000 order only creates durable value if the customer's direct alternative is less attractive after its existing commitments, transfer charges and engineering effort. Measure realized contribution, acquisition cost and payback by cohort. An 8% fee is an assumption. The business is materially sensitive to fee compression and small customer volumes.

## Markets and sizing

The initial serviceable market is the intersection of eligible workloads and available capacity within Australia. Build a named-account pipeline, interview budget owners and map actual signed supplier capacity by site, accelerator, node shape and week. An illustrative Australian cell of 40 buyers each purchasing six seven-day, 64-GPU reservations at $3 per GPU-hour generates $7.74m of annual requested value before failed matching. This example is a sizing tool, not a market estimate. It equals 2.58m requested GPU-hours and assumes all buyers can move their workload and execute every reservation.

The Year 5 forecast instead requires an average 80 active Australian buyers at $1.2m annual spend, 120 other APAC buyers at $1.5m, and 90 US buyers at $2m. That is $456m in annual delivered value. These are bottom-up underwriting targets, not independently validated market share. Contracted and addressable spend must be established through diligence. The [APAC evidence](apac-evidence.md) and [competitive assessment](competitive-assessment.md) identify local opportunities and competing alternatives.

| Market | Role | Entry decision |
|---|---|---|
| Australia | Headquarters, first demand and first live delivery cell | Start with paying Australian buyers and two independent eligible sites. |
| Singapore and Southeast Asia | Regional partnerships and demand discovery | Start a delivery cell only when a named local workload, suitable site and required legal eligibility coincide. Singapore incorporation or sales presence does not imply physical capacity there. |
| Japan and India | Enterprise and domestic AI demand | Prioritize the first market with qualified buyers and verified suppliers. India requires comparison with eligible subsidized compute and local commercial alternatives. |
| United States | Large later market with intense competition | Target entry in Year 4 of the model, subject to Australian and APAC proof, local customer demand and supply agreements. |

A geography decision is based on local execution location, customer needs and costs. It does not permit cross-border data movement or resale without contract and legal review.

## Competition and positioning

Ornn advertises a multi-provider compute marketplace, secondary resale and benchmark data. Compute Exchange advertises reserved GPU capacity, forwards and physical hardware. Direct cloud providers have customer relationships, operational control and potentially lower transaction costs. Local Australian and APAC providers can provide data residency and support without an intermediary. Compare Switchboard with all of them in live procurement. [Ornn Compute](https://ornn.com/product/ornn-compute) · [Compute Exchange](https://compute.exchange/) · [Australian GPU cloud example](https://www.micron21.com/enterprise/mcloud-gpu-nvidia-h100)

Switchboard's potential difference is accountable delivery across independently operated providers, with a practical path from buyer requirements to verified capacity, accurate billing and optional flexibility. It has no proven exclusivity over these capabilities. Its moat, if achieved, comes from supplier rights, repeat buyer workflows, longitudinal delivery data and disciplined risk underwriting. Obtain permission before reusing supplier or buyer data.

## Go-to-market and operating plan

The founders lead sales to Australian infrastructure leaders and procurement owners. In the first 90 days identify 50 named accounts, qualify 20 with budgeted needs, obtain ten actionable requests and target five paying buyers. Simultaneously approach 20 operators, test four and contract three independent suppliers. Target two distinct paid repeat buyers. These are funnel targets, not evidence of traction.

Establish a reference workload and seek permission to compare a real request with Ornn, Compute Exchange and direct cloud offers. Report wins, losses and unfilled requests. Supplier acquisition focuses on weekly available windows and technical readiness rather than nameplate GPU fleet. Partnerships with hardware vendors, data-centre operators, financing firms and systems integrators can introduce counterparties, subject to conflict disclosures and agreed commercial terms.

| Period | Deliverables | Investment decision |
|---|---|---|
| Months 0–3 | Founding team, signed pilot contracts, manual RFQ desk, site testing, first paid reservations and billing | Continue when real buyer demand and technically deliverable supply overlap. |
| Months 4–12 | Buyer dashboard, audit trail, supplier adapters, evidence-based invoicing and first repeat cohorts. Begin APAC discovery. | Expand after two independent sites, repeat orders, fee retention and positive direct contribution. |
| Year 2 | Add one APAC cell with local demand, verified capacity, procurement and compliance support. Build enterprise purchasing controls. | Fund geographic expansion against a cell-level business case. |
| Year 3 | Expand qualifying APAC cells. Pilot optional hand-back and assurance only with priced risk and compatible replacement supply. | Authorize risk separately after reviewed losses, collateral and supplier remedies. |
| Year 4–5 | Enter selected US cells, build enterprise integrations and scale procurement support. | Judge actual contribution, retention and cash use against the model before accelerating. |

## Team and governance

The founding CEO owns fundraising and demand. A supply leader owns operator relationships and rights. The CTO owns integrations, security and delivery evidence. A finance and risk lead owns settlement, credit and the cash forecast. Sales and solutions engineers onboard buyers. Add regional commercial and operations teams when local cells meet the agreed gates. The financial model details annual staffing and cost budgets.

The board reviews quarterly cash, bookings and contribution by cell, buyer and supplier concentration, paid repeat rates, incidents and unresolved disputes. Track beneficial ownership and common site dependencies. Use written delegation of authority for supplier commitments and customer credits. If a principal or assurance business is launched, an independent risk owner controls exposure and may halt new commitments.

## Funding and investor milestones

Seek $70m of staged equity for the five-year agency business, including a 25% buffer on modeled peak annual-end capital usage. The model does not include a principal trading book, inventory acquisition, customer guarantees, supplier loans, GPU ownership or data-centre build-out. Secure separate committed capital before making such promises. Year-end cash estimates are an approximation and must be replaced with a monthly cash schedule before a financing close.

Use the initial tranche for product, Australian supply onboarding, paid buyer acquisition and first fulfillment. Subsequent capital funds regional teams, integrations, enterprise sales and working capital against delivered milestones. The [financial plan](apac-financial-model.md) provides the tranche schedule, cash bridge, headcount and scenarios. Investors should review the sensitivity to fee compression and slower demand before treating the Year 5 margin as durable.

## Key risks

| Risk | Observable signal | Response |
|---|---|---|
| Insufficient local liquidity | Frequent RFQs receive no independent eligible offer | Narrow the cluster class and booking window, develop supply directly and defer expansion. |
| Disintermediation | Buyers contract directly with the first supplier after a trial | Measure retention and test a separately paid procurement and assurance service. |
| Price and fee compression | Direct alternatives match or beat delivered economics | Reduce acquisition and delivery cost, improve service or change pricing. |
| Failed delivery | Readiness tests fail or a shared facility outage affects several suppliers | Track common dependencies, define supplier remedies and price any replacement promise before sale. |
| Geographic and regulatory complexity | Data location, remote access or chip controls prevent an order | Verify site, buyer, end user and applicable rights before booking. Obtain local counsel for each corridor. |
| Scaling ahead of evidence | Hiring and fixed costs grow faster than retained contribution | Gate expansion on local cohort economics and maintain a rolling cash forecast. |

## Diligence required

Prior to a financing close, obtain written quotes and supplier rights for representative Australian clusters, buyer purchase orders, a defensible fee and payment arrangement, legal opinions on the intended flows, and local compensation and infrastructure cost quotations. Verify insurance availability and exclusions for any proposed delivery assurance. Replace assumed prices, supply, sales cycles and staffing with observed data. The plan describes an opportunity and an operating hypothesis. It is not a representation of existing revenue, secured supply or financing.
