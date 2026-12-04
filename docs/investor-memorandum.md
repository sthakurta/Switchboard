# Switchboard

## Investment memorandum

**Australia-first AI compute marketplace**  
Investor discussion draft · 4 December 2026 · USD unless indicated

Switchboard is a proposed marketplace that helps organizations source and use AI compute from qualified providers. A buyer specifies the workload, location, cluster configuration and time window. Switchboard seeks comparable binding offers, coordinates the reservation, verifies the agreed cluster and reconciles delivery against the contract. It will begin in Australia, expand into selected Asia-Pacific markets and enter the United States after establishing repeatable local execution.

The investment thesis is that buyers with time-sensitive, portable AI workloads will pay for reliable procurement and delivery, while suppliers will pay to reach incremental demand and fill capacity. Switchboard's proposed advantage is the combination of local supplier access, workload-specific comparison, delivery evidence and procurement integration. Each part must be validated through paid, repeat transactions.

**Stage.** This is an early-stage investment case. Traction, signed customer and supplier agreements, and financing commitments have not been verified. The model assumes none. Founder biographies, entity details, capitalization and financing terms are to be supplied by the company before the memorandum is used in a financing process.

**Proposed financing.** Seek an initial **$15m equity round** to build the Australian marketplace and establish paid repeat demand. The five-year agency-only model suggests **$70m of staged equity capacity**, including the initial round and a preliminary buffer. The figure is based on annual cash snapshots and excludes a funded market-making book, lending, guarantees and owned infrastructure. It requires monthly cash diligence before it can be treated as sufficient.

## The opportunity

AI teams increasingly need access to accelerators, but purchasing a GPU-hour does not guarantee a usable training cluster. Capacity differs by site, networking, hardware, date, security terms and support. An enterprise buyer may need to evaluate several operators, qualify their contracts, move data and resolve outages before it can run a job. Providers with available capacity must find buyers whose requirements match their inventory and selling rights.

Australia provides a launch market where local delivery, support and customer relationships can matter. The Reserve Bank of Australia reports rising data-centre investment and identifies electricity and grid connections as constraints on new supply. The government's infrastructure consultation notes that much existing and near-term capacity supports cloud and inference. These are indicators of infrastructure activity. They do not quantify uncommitted GPU capacity or Switchboard's addressable revenue. [RBA data-centre investment](https://www.rba.gov.au/publications/insights/australian-economy/2026/data-centre-investment-in-australia.html) · [Australian AI infrastructure consultation](https://www.pmc.gov.au/resources/getting-it-right-building-ai-infrastructure-works-australia)

The initial customer is an AI infrastructure lead at an AI-native company, enterprise ML team or managed AI provider with a budgeted, recurring fine-tuning, training or batch workload. The initial supplier is an operator of a powered, connected Australian cluster with support staff and a contractual right to sell the reservation. Procurement, security and finance teams influence the buying decision.

## Product

The first product combines a staffed procurement desk with software that preserves a complete record of each order.

1. The buyer specifies hardware, node count, network, location, dates, security requirements and budget. Switchboard estimates data movement and other ancillary costs.
2. Qualified suppliers submit time-limited offers that identify the site, topology, all-in charges and remedies. A tightly coupled cluster must be available at one approved site.
3. The buyer selects an offer and signs the order. Switchboard verifies agreed hardware, connectivity and readiness before handoff.
4. Switchboard records service availability, supports dispute resolution and reconciles the invoice and fees. The supplier provides the capacity and operates the cluster under the agreed contract.

Initial orders use an agency model. An optional future assurance product could offer a separately priced cash remedy or replacement, subject to buyer consent, compatible standby supply and funded exposure. Contract hand-back, enterprise workflow controls and supplier financing are potential extensions. These products have separate economics and have not been included as funded principal activities in the base forecast.

## Market entry

| Stage | Commercial objective | Evidence required to invest further |
|---|---|---|
| **Australia, Year 1** | Establish the first buyer and supplier network around an agreed cluster configuration and workload. | Paid orders, repeat purchasing, at least two independent deliverable sites and positive direct contribution. |
| **APAC, Years 2–3** | Enter the first market with qualified customers and local supply. Singapore is a prospecting hub, while Japan and India are additional candidates. | A named buyer requirement, verified local capacity, enforceable rights and a country-specific operating case. |
| **United States, Year 4 onward** | Enter selected delivery markets with local partners and customers. | Demonstrated APAC repeatability, local supply and customer commitments, and a competitive quote against established providers. |

A market is defined by compatible hardware, site, date, contract rights and workload. Singapore and Malaysia, for example, are separate delivery jurisdictions. An advertised facility or a planned data centre is not bookable GPU supply. Public infrastructure spending and AI investment are context, not the company's addressable revenue.

The model's Year 5 scenario assumes an average of 80 active Australian buyers spending $1.2m annually, 120 other APAC buyers spending $1.5m, and 90 US buyers spending $2m. Those figures produce $456m of delivered compute value. At an illustrative $3 per GPU-hour, this is approximately 17,352 continuously sold GPU equivalents across the portfolio. The Australian portion implies approximately 57 bookings per week of a 64-GPU, seven-day cluster. The US portion assumes $180m in the second modeled US year. None of these supply or acquisition rates has been established. These are full-year equivalents and underwriting assumptions, not a measured market size or customer pipeline. A defensible market estimate requires named accounts, actual portable spend, procurement budgets and supplier calendars. [APAC market evidence](https://github.com/sthakurta/Switchboard/blob/main/docs/apac-evidence.md)

## Competition

Ornn advertises capacity across providers, one contracting relationship and resale of unused reservations. Compute Exchange offers reserved capacity, forward delivery and secondary GPU hardware. Hyperscalers and local Australian operators also sell directly. These companies may offer negotiated terms beyond their published descriptions. [Ornn Compute](https://ornn.com/product/ornn-compute) · [Compute Exchange](https://compute.exchange/) · [AWS Capacity Blocks](https://aws.amazon.com/about-aws/whats-new/2025/02/amazon-ec2-capacity-blocks-ml-new-region/)

Switchboard's proposed point of difference is the ability to show that a specific buyer workload can run on a contracted cluster, account for actual delivery and provide commercially useful remedies. Local sourcing and support may help it qualify customers and suppliers in Australia and APAC. Neither is established as exclusive. Repeat purchases and superior outcomes against executable alternatives would demonstrate whether the service earns a fee after the buyer has met the supplier. [Competitive assessment](https://github.com/sthakurta/Switchboard/blob/main/docs/competitive-assessment.md)

## Revenue and unit economics

The base case assumes an **8% agency fee** on eligible delivered compute value, included in the customer price and paid by the supplier. It assumes **1.35% of transaction value** in variable processing, delivery support, expected credit losses and unrecovered claims. Enterprise subscriptions of $60,000 per year are assumed for a subset of buyers and require separate validation.

For an illustrative $100,000 delivered order, the buyer pays $100,000, the supplier receives $92,000 before agreed adjustments, and Switchboard earns an $8,000 fee. After $1,350 in modeled variable costs, contribution is $6,650 before customer acquisition, fixed staff and overhead. Actual prices, fee tolerance, utilization and costs remain unverified.

The buyer's counterfactual includes existing cloud commitments, egress, staging, engineering time, interruption and reruns. Switchboard's sales process will compare actual delivered outcomes against the buyer's approved alternative and retain unsuccessful requests in the denominator.

## Five-year plan

| USD millions except headcount | Year 1 | Year 2 | Year 3 | Year 4 | Year 5 |
|---|---:|---:|---:|---:|---:|
| Delivered compute value | 2.80 | 15.00 | 55.20 | 156.00 | 456.00 |
| Agency and subscription revenue | 0.22 | 1.43 | 5.18 | 14.58 | 41.70 |
| Cash operating result | (6.61) | (10.04) | (13.21) | (13.53) | 0.54 |
| Average employees | 20 | 35 | 55 | 80 | 110 |

The model starts with the first paid placement. Revenue excludes the supplier's share of compute value. Cash operating result is before tax, depreciation, share compensation and financing. It assumes supplier collection or an appropriate settlement partner and excludes principal inventory, guarantees, loans, equipment and data-centre ownership. [Model assumptions and calculations](https://github.com/sthakurta/Switchboard/blob/main/docs/apac-financial-model.md)

The forecast is particularly sensitive to price and recurring product revenue. At a 7% agency fee, all else equal, Year 5 cash operating result becomes a **$4.02m loss**. With no subscriptions, it becomes a **$4.68m loss**. A downside scenario with 60% of buyer volume, a 6% fee and 2% variable cost produces a **$20.92m Year 5 loss**. Management would reduce hiring and defer expansion if actual retention or economics diverge from plan.

## Funding and milestones

The proposed $15m initial equity round funds the first Australian team, supplier qualification, product, sales and operating runway. As an illustrative allocation, reserve $7.2m for 18 months of technical, commercial and operations payroll, $2.0m for product infrastructure and supplier testing, $2.0m for sales and customer acquisition, $1.8m for legal, security and insurance, and $2.0m for administration and liquidity. These allocations total $15m and are a proposed deployment budget, subject to a detailed hiring and cash plan.

The separate annual model implies approximately $12.64m in cash operating losses and implementation capex over the first 18 months, using Year 1 plus half of Year 2. The initial tranche would leave approximately $2.36m before working-capital timing, prelaunch spending, tax and other omitted cash flows. The allocation and model are different views of the same capital, and timing must be reconciled before closing a round. No valuation, ownership percentage or investor terms have been assumed.

| Milestone | Target and evidence |
|---|---|
| First 90 days | Ten budgeted requests, five paying buyers, three independent contracted suppliers and two buyers making a distinct second purchase. Targets are not achieved traction. |
| First Australian cell | At least two independently operated sites with usable capacity in matching windows, repeat paid orders and positive contribution after transaction costs. |
| APAC expansion | One local market with a named customer need, authorized supply, an operating and legal plan, and a path to positive contribution. |
| Scale and US entry | Proven Australian and APAC cohort retention, documented supplier performance, acceptable acquisition payback, local US demand and supply. |

The five-year $70m equity estimate is based on $52.29m peak annual-end modeled cash use, plus a 25% buffer and rounding. It cannot detect a higher intra-year peak. Additional capital for any principal or guarantee business must be underwritten against actual inventory, supplier terms, customer credit, replacement obligations and stress losses.

## Key risks and diligence

- **Market depth.** Australia may not have enough independent supply for a given cluster and window. Verify site ownership, actual calendars and common facility, power and network dependencies.
- **Fee retention.** Buyers may move direct after an introduction. Measure repeat spending and willingness to pay without promotional credits.
- **Delivery and credit.** Supplier failure or buyer default can erase margin. Define supplier remedies and reconciliation terms. Price any additional guarantee against realistic correlated losses.
- **Competitive response.** Established marketplaces and clouds can offer similar workflows. Benchmark signed terms, time to usable capacity and cost per accepted job.
- **Geography and compliance.** Customer residency requirements, privacy, export controls, remote access and resale rights depend on each transaction. Confirm the facts and obtain local advice before enabling a corridor.
- **Execution and financing.** The plan assumes substantial hiring and regional growth without a proven pipeline. Use a rolling cash forecast, cohort economics and investment gates to control commitments.

Before investor commitments, establish the company and financing facts, validate paid buyer orders and supplier rights, obtain comparable quotes, build a monthly liquidity model and confirm legal, insurance and payment arrangements. The company should replace assumptions with observed cohort and delivery data as it launches.

## Supporting diligence

[Investment thesis](https://github.com/sthakurta/Switchboard/blob/main/docs/investment-thesis.md) · [Detailed business plan](https://github.com/sthakurta/Switchboard/blob/main/docs/investor-business-plan.md) · [Financial model](https://github.com/sthakurta/Switchboard/blob/main/docs/apac-financial-model.md) · [Market evidence](https://github.com/sthakurta/Switchboard/blob/main/docs/apac-evidence.md) · [Competitive assessment](https://github.com/sthakurta/Switchboard/blob/main/docs/competitive-assessment.md)
