# Australia-first financial plan

**Investor underwriting case · 4 December 2026.** USD millions unless otherwise stated. Operating year one begins with the first paid placement. This is a planning model with no contracted customers, suppliers or financing. [Run the model](apac_financial_model.py) with Python 3. The prior international workbook and $100m estimate cover an earlier strategy and are superseded for this agency case.

The recommended financing capacity is **$70m equity**, released in stages, for a five-year agency marketplace. Annual snapshots put peak equity use at $52.29m at the end of Y5. A 25% buffer and rounding yields $70m. This annual model cannot identify intra-year cash peaks. Weekly funding schedules, taxes, intra-year timing and financing costs require diligence before treating $70m as committed sufficiency. The estimate assumes no equipment ownership, inventory purchase, principal credit book or funded delivery guarantee. Those opportunities need separately approved risk capital. It assumes supplier collection or a licensed payments partner, with no customer funds counted as company cash.

## Operating build

| Assumption | Y1 | Y2 | Y3 | Y4 | Y5 |
|---|---:|---:|---:|---:|---:|
| Australia average active paying buyers | 8 | 20 | 40 | 60 | 80 |
| Other APAC average active paying buyers | 0 | 6 | 24 | 60 | 120 |
| US average active paying buyers | 0 | 0 | 0 | 20 | 90 |
| Average annual Australia buyer spend, $m | 0.35 | 0.60 | 0.90 | 1.10 | 1.20 |
| Average annual other APAC buyer spend, $m | — | 0.50 | 0.80 | 1.10 | 1.50 |
| Average annual US buyer spend, $m | — | — | — | 1.20 | 2.00 |
| Australia delivered GMV | 2.80 | 12.00 | 36.00 | 66.00 | 96.00 |
| Other APAC delivered GMV | — | 3.00 | 19.20 | 66.00 | 180.00 |
| US delivered GMV | — | — | — | 24.00 | 180.00 |
| **Total delivered GMV** | **2.80** | **15.00** | **55.20** | **156.00** | **456.00** |
| Average FTE | 20 | 35 | 55 | 80 | 110 |

Average active buyers represent full-year equivalents. Spend is delivered GPU capacity spend per full-year equivalent, excluding tax and separately invoiced ancillary charges. Transactions may include both connected clusters and other eligible capacity. The model does not treat a GPU-hour in Australia as interchangeable with one in Singapore or Japan. Regional estimates are management assumptions, not contracted pipeline or market-size measurements. At an illustrative portfolio average of $3 per GPU-hour, Y5 GMV represents 152 million delivered hours, or roughly 17,352 continuously sold GPUs. Fleet capacity, configuration and geographic overlap must be reconciled against site calendars.

## Revenue and cost

Agency fee is 8% of delivered, eligible compute GMV, included in the buyer's quoted compute price and paid by the supplier. Additional variable costs total 1.35% of GMV for payment, delivery support, unrecovered claims and expected credit losses. A $60,000 annual enterprise subscription is assumed for 0%, 15%, 20%, 25% and 30% of average buyers respectively. The subscription is incremental and requires separate willingness-to-pay evidence. Fees and subscriptions are company revenue. GMV is the value of capacity purchased by customers.

| Base case, $m | Y1 | Y2 | Y3 | Y4 | Y5 |
|---|---:|---:|---:|---:|---:|
| Agency fees | 0.22 | 1.20 | 4.42 | 12.48 | 36.48 |
| Enterprise subscriptions | 0.00 | 0.23 | 0.77 | 2.10 | 5.22 |
| **Economic net revenue** | **0.22** | **1.43** | **5.18** | **14.58** | **41.70** |
| Variable costs | (0.04) | (0.20) | (0.75) | (2.11) | (6.16) |
| Payroll, fully loaded cash | (3.60) | (6.48) | (10.45) | (15.60) | (22.00) |
| Other fixed cash costs | (3.20) | (4.80) | (7.20) | (10.40) | (13.00) |
| **Cash operating result** | **(6.61)** | **(10.04)** | **(13.21)** | **(13.53)** | **0.54** |
| Implementation capex | (0.40) | (0.60) | (0.80) | (1.10) | (1.40) |

Cash operating result excludes taxes, depreciation, stock compensation and financing. Headcount costs assume average fully loaded annual pay of $180k in Y1, rising to $200k by Y5, in USD equivalent. This is a deliberate budget for specialist global staff and is not a salary survey. Actual role-level offers, superannuation, foreign payroll and currency exposures need bids. Australia's reported May 2026 full-time ordinary earnings average was A$2,083.70 per week across occupations, a broad context rather than an estimate of specialist technology costs. [Australian Bureau of Statistics](https://www.abs.gov.au/statistics/labour/earnings-and-working-conditions/average-weekly-earnings-australia/may-2026)

Other fixed costs cover hosting, lab compute, supplier integration, security, legal and audit, travel, commercial programs and administration. Y1 allocation is $0.9m product/cloud/lab, $0.9m legal/security/insurance, $0.8m sales and customer acquisition, and $0.6m other operations. The base case uses a uniform USD accounting unit. Actual Australia payroll and local supplier contracts may be AUD, with other settlement currencies. Match currency assets and liabilities where possible, price FX fees into contracts and report sensitivity. For illustration, a 10% increase in the USD cost of the entire Y5 payroll would lower operating result by $2.2m. The model does not forecast an exchange rate.

## Transaction economics

For a 64-GPU connected cluster for seven days, at a hypothetical buyer price of $3 per GPU-hour, 10,752 available GPU-hours generate $32,256 of GMV. The 8% agency fee is $2,580.48 and the supplier receives $29,675.52 before any negotiated credits. Variable cost at 1.35% is $435.46, leaving $2,145.02 direct contribution before acquisition, fixed staff and overhead. Availability, configuration, taxes and transfer costs must be verified for each actual order. A 45-minute whole-cluster outage reduces billed hours by 48 and GMV by $144, assuming the agreed contract charges only delivered available time.

A buyer's avoided cost is the direct alternative including data movement, staff, interruptions and reruns. An 8% fee is not established willingness to pay. A one-percentage-point reduction costs $4.56m in Y5. At a 7% fee, all else equal, Y5 cash operating result falls to a $4.02m loss. Without Y5 subscription revenue the agency business loses $4.68m. Fixed cash costs of $35m divided by 6.65% transaction contribution give approximately $526m of annual GMV needed to break even without subscriptions, holding cost structure fixed.

## Equity and liquidity

Receivables are approximated as 45 days of annual agency fees and subscriptions at each year end. The actual cash impact depends on monthly sales, collection seasonality, seller deductions and subscriber payment terms.

| Y5 annual-end equity bridge | $m |
|---|---:|
| Cumulative cash operating losses through Y5 | 42.85 |
| Cumulative implementation capex | 4.30 |
| Year-end agency and subscription receivables | 5.14 |
| **Annual-end equity use** | **52.29** |
| 25% reserve, rounded up | **70.00** |

The bridge assumes no customer deposits or supplier payables finance company operations, no debt, no changes in other working capital, no cash tax, no unpaid share compensation, and zero prelaunch expense beyond the stated Y1 budget. Prelaunch spend must be explicitly added if incurred before Y1. The maximum annual-end equity use is not the actual intra-year maximum. Build a weekly cash model from contractual billing and payroll before funding commitments.

A suggested release schedule is $15m initially, $25m after paid repeat procurement and qualified supplier depth, and $30m after regional contribution and a funded US entry plan. Tranches are authorizations, not cash burn targets. Establish a 13-week liquidity forecast and keep committed runway for the next milestone. Different board and investor preferences can change the draw schedule without changing the modelled total.

## Cases and risks

| Five-year outcome | Upside | Base | Downside |
|---|---:|---:|---:|
| Average buyer volume versus base | 130% | 100% | 60% |
| Agency fee / variable cost | 8.5% / 1.35% | 8% / 1.35% | 6% / 2% |
| Y5 GMV | 592.80 | 456.00 | 273.60 |
| Y5 cash operating result | 14.17 | 0.54 | (20.92) |
| Peak annual-end equity use | 41.77 | 52.29 | 82.00 |
| Equity including 25% buffer, rounded | 55 | 70 | 105 |

Downside keeps the full fixed hiring schedule, reduces customer volumes and subscription accounts, compresses the fee and raises variable cost. Funding that path is not a recommendation. Reduce hiring and geographic expansion if demand or fee retention misses gates. The upside and downside have no incremental or reduced fixed spending, so both are sensitivities rather than complete operational budgets.

## Additional market-making capital

The $70m agency model offers no economic revenue from principal spreads or lending. A separately approved market-making book would require cash for unsold purchased capacity, buyer receivables, replacement obligations, collateral, funding costs, credit and FX losses. Illustrative stress for a $10m purchased block includes $10m full inventory loss at zero sale and no recovery, plus any separately contracted delivery claims. A receivables facility may finance eligible invoices after sale, subject to its borrowing base, but cannot be assumed to finance unsold inventory. Size such a book bottom-up once tenure, live supplier quotes, purchaser credit terms, insurer coverage and enforceable recourse exist. The $70m estimate cannot fund an unspecified principal program.

## Diligence priorities

Replace each major assumption with evidence in sequence. Obtain repeat paid purchase orders and matched supplier offers in Australia, then test a specific APAC country with local supply and buyers. Validate realized fees, actual delivery costs, technical staffing and procurement cycle. For US entry require contracted buyers and suppliers in a compatible cell. Confirm statutory revenue presentation, GST and other tax, local entity requirements, receivable terms and FX exposures with advisers. Reforecast quarterly using actual cohort contribution, live inventory and cash collections.
