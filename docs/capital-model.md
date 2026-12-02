# Capital plan and operating model

**Investment decision, 3 December 2026.** Underwrite **$100 million of staged equity and a $20 million committed receivables facility** for five operating years across three regions. The base case requires its greatest equity investment in month 54, at $76.97m. Facility utilization peaks later at $13.28m. The $120m authorization includes contingency and undrawn credit. The previous version of this plan, for a US-led business, required $65m of equity. The additional $35m pays for the European and Asia-Pacific build described in section 6. Forecast volume and revenue are unchanged. The lender must confirm terms before the principal desk launches. No party has supplied a binding price, credit offer, or volume commitment for this model.

Open the [editable financial workbook](capital-model.xlsx) to change pricing, capacity, staffing or financing terms. The summary recalculates from 60 monthly periods per scenario. The [reference model](capital_model.py) reproduces the baseline with Python 3 and the standard library. Run `python3 capital_model.py --csv` for all 180 monthly observations. All figures use nominal US dollars. Y1 begins with manual, paid placements, before general availability. Fractional buyers and GPUs are period averages.

## 1. Build sales from two constrained sides

An active buyer can reserve many GPUs for a few days or fewer continuously. “Concurrent GPUs per buyer” converts billable reserved hours into average demand. Each actual contract specifies a homogeneous hardware, performance and geography class. Portfolio averages serve planning alone. Each month, billed hours equal the lesser of buyer demand and 75% of qualified supplier hours. The remaining 25% allows for fragmentation, timing and unavailable topology. Diligence must measure this haircut by market cell.

| Operating assumption | Y1 | Y2 | Y3 | Y4 | Y5 |
|---|---:|---:|---:|---:|---:|
| Paying buyers at year end | 24 | 64 | 132 | 250 | 390 |
| Average active buyers during year | 12 | 44 | 98 | 191 | 320 |
| Concurrent GPUs per active buyer | 24 | 46 | 68 | 90 | 115 |
| Qualified supplier GPUs assumed accessible | 1,200 | 4,800 | 14,000 | 34,000 | 70,000 |
| Delivered, billable GPU-hours, millions | 2.52 | 17.73 | 58.38 | 150.58 | 322.37 |
| Average buyer price per delivered GPU-hour | $3.20 | $3.05 | $2.90 | $2.75 | $2.65 |
| Principal share of total compute GMV | 0% | 0% | 5% | 10% | 15% |
| Enterprise subscription attachment | 0% | 20% | 30% | 35% | 40% |

**Why price requires underwriting.** Voltage Park publishes a starting H100 price of $1.99/hr. Runpod lists $4.39/hr for an H100 SXM Secure Cloud Pod and $4.79/hr for H100 SXM clusters on its December 1 pricing sheet. Lambda's on-demand page lists $4.59 per GPU-hour for its eight-GPU HGX H100 configuration. These offers have different host specifications, topology, availability and service terms. The $3.20 blended launch price and wholesale discount are hypotheses. A buyer with equivalent deliverable capacity at $1.99 has little reason to purchase that same service at $3.20. Capture executable matched quotes, all-in egress, delivery SLA and cost per completed workload before extrapolating a spread. [Voltage Park pricing](https://voltagepark.com/pricing) · [Runpod pricing](https://www.runpod.io/pricing) · [Lambda on-demand instances](https://lambda.com/instances)

**Volume is the larger bet.** Y5 entails an average of 36,800 GPUs billed continuously and roughly $2.67m annual compute spend per active buyer. Relative to Y1, the model requires 26.7 times as many average buyers and almost 4.8 times as much compute per buyer. Expanding individual accounts, retention and verified supplier depth matter more than adding logos. Buyer counts are net of churn. At 10% annual churn on opening accounts, Y3 requires about 74 gross additions, including about six replacements. Growth assumptions beyond the initial cell require new qualified markets that can repeat its performance. The plan now expects those markets to be spread across regions: as a planning split, about 60% of Y5 volume from North America, 25% from Europe and 15% from Asia-Pacific. No non-US volume has been demonstrated.

**Revenue mechanics.** An 8% fee applies to the agency portion of delivered, eligible compute GMV, inside the buyer price. The supplier receives 92%, subject to agreed adjustments. The principal desk earns realized sales less the cost of every capacity hour it committed to purchase. The model buys at 80% of the undisturbed base-case buyer price for that year, then sells 93% of purchased hours. Principal orders also generate variable costs. The enterprise plan adds $60,000 per subscribed account per year for controls, policy and reporting. Verify it in paid procurement trials. Taxes and separately billed ancillary services are outside compute GMV.

## 2. Test a single order and a single account

| Transaction | Economics |
|---|---|
| Agency, 8 GPUs × 72 billable hours at $3.20 | Buyer $1,843.20. Supplier proceeds $1,695.74. Fee $147.46. Expected variable cost at 1.35% of GMV is $24.88, producing $122.57 contribution using unrounded figures. |
| Principal, 10,000 Y3 hours committed at $2.32 | Supplier is due $23,200. Selling 9,300 hours at $2.90 produces $26,970 in GMV and $3,770 trading margin, or 13.98%. After $364.10 of expected variable cost, contribution is $3,405.91 before interest and fixed costs. |
| Unsold capacity | At the base wholesale discount, the book covers supplier cost at 80% sell-through and beats the agency's 8% fee at approximately 87.0%, before incremental financing and risk capital. A 20% resale price decline at 78% fill turns a 10,000-hour Y3 block into a $5,104 trading loss before service costs. |
| Y3 acquisition sanity check | Commercial payroll plus GTM enablement totals about $9.84m. Dividing by 74.4 gross additions gives roughly $132k per new logo. Average Y3 contribution per active buyer is about $138k/year, implying 11.5 months' simple payback at full average account volume, close to the 12-month limit. The budget also funds partnerships and expansion. A six-month ramp delays cash payback, and new accounts can be smaller. Track actual cohorts before expanding headcount. |

Variable costs include bank/payment processing at 20 basis points of GMV, metering and variable delivery support at 60 bp, incremental unrecovered SLA/remediation costs at 35 bp, and credit losses at 20 bp. Ordinary non-delivery reduces eligible GMV before the fee accrues. The 35 bp covers additional cash outlays or credits borne by Switchboard. The payment budget assumes enterprise bank transfers, direct supplier invoices or a regulated settlement partner. Secure payment-provider quotes for the actual payment mix. A one-percentage-point increase in variable costs reduces Y5 contribution by $8.54m.

## 3. Five-year operating case

**USD millions.** Economic net revenue equals agency fees plus realized principal margin plus subscriptions. It gives management a consistent measure when principal and agency volumes change. Formal gross or net statutory presentation requires a controller's contract-by-contract accounting assessment. In Y5 the illustrative gross-principal presentation would show $193.91m of revenue and $110.23m of principal capacity cost, yielding the same $83.68m of economic net revenue before direct costs. Figures are rounded.

| Base case | Y1 | Y2 | Y3 | Y4 | Y5 |
|---|---:|---:|---:|---:|---:|
| Delivered compute GMV | 8.07 | 54.08 | 169.29 | 414.11 | 854.28 |
| Agency fees | 0.65 | 4.33 | 12.87 | 29.82 | 58.09 |
| Principal margin, after cost of unsold hours | — | — | 1.18 | 5.79 | 17.91 |
| Subscription revenue | — | 0.53 | 1.76 | 4.01 | 7.68 |
| Economic net revenue | 0.65 | 4.85 | 15.81 | 39.62 | 83.68 |
| Variable costs and expected losses | 0.11 | 0.73 | 2.29 | 5.59 | 11.53 |
| Contribution | 0.54 | 4.12 | 13.53 | 34.02 | 72.15 |
| Payroll / loaded cash compensation | 5.63 | 12.74 | 21.95 | 33.46 | 45.85 |
| Fixed non-payroll | 4.10 | 7.70 | 11.70 | 15.90 | 20.60 |
| **Cash operating result** | **(9.19)** | **(16.32)** | **(20.12)** | **(15.33)** | **5.70** |
| Implementation capex | 0.30 | 0.50 | 0.80 | 1.00 | 1.30 |
| Drawn facility interest | — | — | 0.07 | 0.36 | 1.11 |

At Y5 mix and account monetization, operating break-even requires about **$787m annual GMV** ($66.45m fixed cash costs divided by 8.45% realized contribution/GMV, including subscriptions). The base case clears that by 9%. This threshold rises if subscription uptake lags or the agency fee compresses. A one-point cut to the agency fee costs approximately $7.26m in Y5, which is more than the whole Y5 profit.

| Agency fee held for five years | Y5 cash operating result, $m | Peak equity in use, $m | Buffered equity budget, $m |
|---|---:|---:|---:|
| 8% (base) | 5.70 | 76.97 | 100 |
| 7% | (1.56) | 86.38 | 110 |
| 6% | (8.83) | 97.89 | 125 |
| 5% | (16.09) | 110.03 | 140 |

Setting the principal share to zero throughout, with sold demand retained on agency terms and the same staffing, yields a $1.96m Y5 operating loss, a $105m buffered equity requirement, and zero modeled line draw. With the international cost base, an agency-only company at this volume does not reach profit by Y5. It needs either the principal desk to work, more volume, or a smaller team.

### Hiring and uses of cash

| Average staffed positions or cash budget | Y1 | Y2 | Y3 | Y4 | Y5 |
|---|---:|---:|---:|---:|---:|
| Engineering, product, reliability and security FTE | 13 | 27 | 43 | 62 | 80 |
| Commercial, integration and marketplace operations FTE | 7 | 16 | 28 | 42 | 58 |
| Risk, finance, legal and administration FTE | 4 | 10 | 18 | 28 | 38 |
| Total FTE | 24 | 53 | 89 | 132 | 176 |
| Lab compute, certification and control-plane baseline, $m | 0.9 | 1.5 | 2.4 | 3.2 | 4.0 |
| External legal, audit, security and insurance, $m | 1.6 | 2.8 | 3.6 | 4.4 | 5.4 |
| Sales tools, travel, channel enablement and acquisition programs, $m | 0.8 | 1.8 | 3.3 | 5.0 | 7.0 |
| Recruiting, back office, premises, bank fees and general overhead, $m | 0.8 | 1.6 | 2.4 | 3.3 | 4.2 |

Year-one average loaded cash compensation is $250k for technical staff, $220k for commercial and operations staff including variable pay, and $210k for finance/risk/administration. Annual inflation is 3%. BLS measured benefits at 30.0% of private-industry employer compensation in June 2026. At that ratio the $250k technical budget implies roughly $175k in wages. This is a hiring budget for a US-led distributed team. Staff in Europe and Asia are budgeted at the same loaded rates, which is conservative for most locations outside London. Check actual role mix and local payroll quotations as hiring starts. Equity compensation and dilution sit outside this cash model. [BLS employer compensation release](https://www.bls.gov/opub/ted/2026/compensation-costs-for-private-industry-workers-averaged-46-89-per-hour-worked-in-june-2026.htm)

## 4. Trace the funding request to cash exposure

The agency contract requires direct supplier collection or partner settlement. Invoices for agency fees and subscriptions build fee receivables. On principal orders, Switchboard collects the gross invoice after 45 days and pays the provider after 15. Each monthly balance uses that month's run rate × 12 / 365 × days outstanding. This approximates run-rate exposure and can overstate receivables during rapid growth. Obtain weekly invoice schedules, borrowing-base certificates, and a 13-week treasury forecast before releasing trading capital.

The assumed facility advances the lesser of 70% of eligible principal receivables and the principal receivables/payables gap. Interest is 10% per annum on the modeled draw. Equity funds fees receivable, lender haircuts, ineligible claims, pre-revenue investment, and the desk's segregated reserve. The reserve includes $1m maximum net exposure to a single buyer, 15% of one month of principal purchase cost for unplaced inventory and 2% of a month's principal GMV for extra replacement costs. This is a planning floor. Scale it for correlated defaults, supplier collateral calls and outage duration before committing capacity. A 30-day maximum purchased tenor with at least 85% creditworthy, enforceable offtake underpins the budget.

| Peak equity bridge at month 54 | $m |
|---|---:|
| Cumulative payroll | 96.71 |
| Cumulative fixed non-payroll | 49.70 |
| Less cumulative contribution | (84.34) |
| Cumulative implementation capex | 3.25 |
| Cumulative interest on drawn debt | 0.92 |
| Working capital outstanding | 19.02 |
| Less revolver draw at month 54 | (10.86) |
| Segregated desk loss reserve | 2.56 |
| **Peak equity in use** | **76.97** |
| 25% contingency, then round up to next $5m | **100.00 total equity** |

The $20m facility is separately sized from peak eligible draw of $13.28m at month 60, plus 25% headroom and rounding. At that date the model has $23.26m operating working capital, $2.91m ring-fenced reserves and $73.60m equity in use. With no revolver, equity-funded working capital and no drawn interest, the base peak would be $87.26m, or **$110m fully equity-funded with the same buffer**. A credit facility conserves equity but finances eligible invoices only. Lender credit committees may exclude small buyers, foreign receivables and disputed invoices. Do not activate maker bookings subject to unsupported terms.

**Release the authorization in stages.** Fund $18m for launch, binding agency placements, repeat buyer proof, the head-to-head competitor test and European discovery. It covers modeled equity use to about month 17. Release $32m for repeatable acquisition and fulfillment and the first European cell once cell-level liquidity, references, fee retention and contribution meet the operating gates. Together the first two tranches cover modeled use to about month 35. Release the final $50m, which includes the Asia-Pacific build, against a reviewed loss history, signed lender and supplier terms, independent risk controls and a cell outside the US meeting its gates. Arrange up to $20m in revolving capacity before issuing principal guarantees. These are illustrative commitment sizes. If a gate slips, revise the hiring and geography plan while runway remains. Measure total restricted and unrestricted liquidity weekly.

## 5. Stress the balance sheet before opening the book

| Five-year scenario | Upside | Base | Downside, controls held open |
|---|---:|---:|---:|
| Buyer count vs base | 130% | 100% | 55% |
| Buyer price vs base, with supplier commitment price held | 105% | 100% | 80% |
| Agency fee / maker sell-through | 8.5% / 96% | 8.0% / 93% | 5.5% / 78% |
| Collection days / credit loss, bp of GMV | 35 / 15 | 45 / 20 | 75 / 80 |
| Y5 GMV, $m | 1,146.65 | 854.28 | 375.88 |
| Y5 economic net revenue, $m | 128.32 | 83.68 | 5.89 |
| Y5 cash operating result, $m | 46.96 | 5.70 | (67.89) |
| Peak equity in use, $m / month | 47.80 / 42 | 76.97 / 54 | 188.12 / 60 |
| Buffered equity + credit facility, $m | 60 + 20 | 100 + 20 | 240 + 15 |

The downside deliberately leaves staffing and desk participation on the base schedule while slower demand, buyer defaults and price compression push realized sales below the presold threshold. It illustrates continued trading through a failed control. A $255m financing package would fund five years of this path and still leave an unprofitable company. If signed offtake falls below 85%, lenders reject material receivables, or the desk cannot earn the agency return after financing and expected losses, stop new principal trades. Run down the 30-day inventory. Redirect eligible demand to agency orders, pause new-region hiring, and resize fixed costs. Even an all-agency downside with *unchanged staffing* loses $48.89m in Y5. Cost reduction is essential alongside risk closure.

**Liquidity shocks worth putting in the supplier contract.** At base month 60 the monthly principal purchase bill reaches $11.03m. A move from 15 days in arrears to 30 days in advance needs roughly **$16.3m additional liquidity** at that run rate. A buyer settling 30 days late on a $1m unsecured line consumes $1m of cash until collection, with a full $1m principal loss on zero recovery. A single counterparty can dominate compute contracts. CoreWeave disclosed that Microsoft supplied approximately 67% of its FY2025 revenue and described using prepayments, letters of credit and guarantees to manage exposure. Require insurer, factor or buyer collateral above approved net lines, and aggregate affiliated buyers and physical operators before credit approval. [CoreWeave FY2025 Form 10-K](https://www.sec.gov/Archives/edgar/data/1769628/000176962826000104/crwv-20251231.htm)

## 6. What the international build adds

The revision of 3 December 2026 changes cost inputs only. Buyers, volume, price, fee and principal assumptions are those of the US-led version.

| Addition to the earlier plan | Y1 | Y2 | Y3 | Y4 | Y5 |
|---|---:|---:|---:|---:|---:|
| Engineering FTE: regional supplier adapters, residency evidence, ownership screening | 1 | 3 | 5 | 7 | 8 |
| Commercial FTE: European general manager and team, then India and Japan | 2 | 5 | 8 | 10 | 11 |
| Risk, finance and legal FTE: export-control compliance, regional finance and counsel | 1 | 3 | 4 | 5 | 6 |
| Legal, audit and insurance, $m: company formation in five jurisdictions, export-control and payments advice, local audit and tax | 0.6 | 1.1 | 1.3 | 1.4 | 1.4 |
| Market entry, offices, regional benchmark runs and overhead, $m | 0.5 | 1.4 | 1.9 | 2.2 | 2.4 |
| **Added cash cost, $m** | **2.0** | **5.1** | **7.3** | **9.1** | **10.2** |

Cumulative added cost is about $33.6m over five years and about $27.2m by the peak in month 54. That $27.2m is the whole increase in peak equity in use, from $49.79m to $76.97m. With the 25% buffer and rounding it becomes the $35m increase in the equity budget. Three costs are excluded and need quotes before the first order in each region: foreign-exchange exposure on non-dollar fees, withholding and indirect taxes on cross-border fees, and any regulatory capital a local payment or broking licence might require. The design avoids the last by never holding client money.

**Why volume is unchanged.** The earlier plan assumed Y5 volume could be won mainly in the US. The competitor review makes that unlikely: Ornn, Compute Exchange and SF Compute are live there with more capital. The same volume is now expected from three regions. This makes the international spend the price of keeping the base case plausible, with no additional revenue credited for it. If non-US cells add volume on top of the US forecast, the upside case applies.

**Before relying on the number.** Obtain at least three comparable written supply offers with permission to sell, enforceable price/availability windows, payout timing, topology and credits. Reconcile pilot invoices to delivered hours. Interview buyers on fee tolerance and obtain paid purchase orders across at least two suppliers. Secure a lender's eligible-receivables term sheet and quotes for insurance, bank processing, technical hiring and local compliance. Replace proxy rates monthly and rerun collection, volume, mix and haircut sensitivities. Lease deposits, GPU ownership, data-center construction, tax leakage, material FX exposure and multi-year take-or-pay contracts would require new underwriting. Cash operating result is before tax, depreciation, stock compensation and financing. Build entity-level tax schedules when the footprint and contract structures are known.
