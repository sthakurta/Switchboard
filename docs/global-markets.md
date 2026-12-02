# Global market assessment

**Research cut-off 3 December 2026.** Launch in the United States, open Europe as the second market inside Year 1, and open Asia-Pacific in Year 2 with India as the first demand market and Japan as the second. Treat the Gulf and Southeast Asia as sources of supply for approved buyers, and leave mainland China out. Outside the US, announced capacity runs far ahead of capacity that is switched on, so each market should be sized on live, rentable clusters and named buyers.

Geography here means where the job runs. A US company with data that must stay in Germany is a German-market buyer.

## Ranking

| Rank | Market | Role for Switchboard | When | Main reason | Main obstacle |
|---|---|---|---|---|---|
| 1 | United States and Canada | Launch market | Now | Deepest demand and the most independent suppliers | The most crowded field: Ornn, Compute Exchange, SF Compute and NVIDIA's free matching |
| 2 | Europe: UK, Nordics, Germany, France | Second market | Discovery from month 1, first paid orders by month 12 | Fragmented suppliers, quote-only reserved pricing, residency rules that differ by country, no local reserved-capacity venue | Smaller rentable market, long grid queues, payment rules for marketplaces |
| 3 | India | First Asia-Pacific demand market | Year 2 | About fifteen providers, wide gap between public and commercial prices, no US destination licence | Government price anchor, payment licensing, a public channel closed to intermediaries |
| 4 | Japan | Second Asia-Pacific demand market | Year 2 to 3 | High prices, several subsidised suppliers, workable payment rules | Relationship-led buying, little public price data |
| 5 | Singapore and Malaysia | Supply source and regional legal base | Year 2, supply side only | Capacity looking for new tenants after the November US rule | Chips now need a US licence; heavy customer-screening duties |
| 6 | UAE, Saudi Arabia, Qatar | Supply relationships only | Year 3 or later | Very large announced programmes | Few sellers, bilateral deals, little live capacity, end-user restrictions, physical security |
| 7 | Australia | Watch | Review in Year 2 | Large announced supply that will need buyers | Little is live; no public demand programme found |
| 8 | South Korea, Taiwan, Indonesia, Latin America, Africa | Not planned | — | — | State or conglomerate procurement, or too little rentable capacity |
| — | Mainland China | Excluded | — | — | State-run platforms, ownership caps, US rules on serving China-headquartered buyers |

## The November 2026 US export rule changes the map

On 19 November 2026 a US Commerce Department rule took effect with no transition period. It affects every market below. [Baker McKenzie summary, 18 November 2026](https://sanctionsnews.bakermckenzie.com/bis-restricts-remote-access-to-advanced-ai-chips-and-formally-rescinds-the-ai-diffusion-rule/) · [Federal Register rule](https://www.govinfo.gov/content/pkg/FR-2026-11-19/html/2026-23529.htm)

- **Five new licence-required destinations.** Advanced AI chips shipped to Singapore, Malaysia, Indonesia, Thailand and Brazil now need a US licence, unless the end user is US-headquartered or US-parented and files monthly reports.
- **A worldwide end-use test.** A licence is required when a supplier knows that chips are going to any data centre outside the US that provides more than a set amount of computing power to companies headquartered in, or ultimately owned from, China, Macau or other embargoed countries. Indirect access counts, such as a Canadian firm training a model for a Chinese parent. The threshold can be met across linked sites.
- **A duty to check.** Suppliers must investigate their data-centre customers' tenants even when nothing looks suspicious. A data centre that cannot produce this information is presumed to be a problem.
- **Brokers are not addressed.** The rule does not say how an intermediary that places tenants is treated, or who must apply when several parties know the facts.
- **The earlier three-tier country system is formally withdrawn.** The UAE remains restricted except for approved entities.

**What this means for Switchboard.** Every supplier outside the US now has to know who its tenants ultimately are. An intermediary that places tenants without a verified ownership file is a liability to the supplier. One that supplies a complete, current file for every buyer is useful to it. Buyer ownership screening therefore moves from a compliance cost to a product requirement in the [specification](product-spec.md), and Switchboard must be able to stop quotes and scheduled starts the day a rule changes. Reported knock-on effects, which rest on one secondary account of a Bloomberg story, are that Asian operators who lost China-linked tenants are offering spare capacity to US and European buyers, and that regional banks are reviewing who uses their data-centre clients' GPUs.

## Price evidence by region

Silicon Data's regional series gives approximate quarterly median H100 rental prices for the third quarter of 2026. [Silicon Data, 31 July 2026](https://www.silicondata.com/blog/h100-rental-prices-by-region-q3-2026)

| Region | Independent cloud, $/GPU-hour | Hyperscaler, $/GPU-hour | Note |
|---|---:|---:|---|
| US East | 2.90 | 5.40 | Independent rate recovered from about 1.35 a year earlier |
| US West | 2.00 | 6.10 | |
| Canada | 2.30 | 5.40 | |
| Nordics | 3.30 | 5.20 | Highest independent rate of any region |
| Rest of Europe | 2.90 | 5.60 | Held near 2.50 for six quarters before rising |
| Middle East | Not stated | 6.10 | Thinnest data coverage |
| Asia-Pacific | 2.00 to 2.30 | 4.80 | |

Three points follow. Independent-cloud prices no longer differ much between the US and Europe, so cross-border price arbitrage is a weak basis for a business. Hyperscalers still charge about twice the independent rate everywhere, so the buyer saving from qualifying an independent supplier is real in every region. And these are on-demand medians: no source publishes regional prices for reserved clusters or for the newer Blackwell chips, which are quote-only in Europe and Asia. Global benchmark levels at the cut-off were about $2.87 to $3.04 for H100 and $7.21 to $8.95 for B200, with H100 up roughly 50% over 2026.

## North America

**United States.** The launch case is unchanged, with a narrower product. See [Switchboard and Ornn compared](ornn-comparison.md) for why the US offer concentrates on reserved, connected clusters with verified delivery.

**Canada.** Add Canada to the launch cell at low cost. On 26 November 2026 the federal government raised its AI Compute Access Fund to C$1bn, aimed at small and medium-sized companies, with terms that favour computing capacity owned, operated and governed in Canada. Press reports put the reimbursement at 80% of costs with a Canadian sovereign provider and 50% otherwise. Buyers appear to choose their own provider, so a service that compares eligible Canadian providers has a natural role. Whether an intermediary's fee can be reimbursed is unknown and must be confirmed in the programme guide. [Government of Canada, 26 November 2026](https://www.canada.ca/en/innovation-science-economic-development/news/2026/11/government-of-canada-boosts-the-ai-compute-access-fund-with-700-million-expansion.html)

## Europe

**Recommendation: the second market, started in Year 1.** Europe has the conditions under which a neutral procurement agent adds most: many mid-sized suppliers, no published reserved prices, scarce new-generation capacity, residency and certification rules that differ by country, and no local competitor.

**Supply is fragmented and much less is live than announced.**

- One tracker counts 42 European independent-cloud sites with only 156 MW live. A November mapping of the Nordics found about 42 MW of disclosed AI capacity live against roughly 2.9 GW announced. Both are secondary sources.
- Deutsche Telekom's Industrial AI Cloud in Munich went live on 4 February 2026 with nearly 10,000 Blackwell GPUs and said it was running at over a third of capacity. That is a large supplier with unsold capacity and a reason to work with a sales channel. [Deutsche Telekom, 4 February 2026](https://www.telekom.com/en/newsroom/latest-updates/media-information/2026/2/germany-s-first-ai-factory-for-industry)
- Nebius reports 75 MW live in Finland with larger sites in Finland and France to follow. Mistral's own compute site near Paris is 44 MW, with sources split on whether it is operating. Nscale's Norwegian site lost OpenAI as its tenant and now serves Microsoft. Fluidstack was reported in April 2026 to have dropped its 1 GW French project to concentrate on the US.
- Grid connection is the binding limit. Queues in Frankfurt, London, Amsterdam, Paris and Dublin are reported at seven to ten years, and Nordic grid operators warned in June 2026 that requests exceed capacity.
- New-generation chips are tight. One capacity seller reported four to seven month lead times in June 2026 for blocks of more than 100 B200 GPUs in the EU, while H100 was readily available. Sellers have a reason to stress scarcity, and no European utilisation data exists.

**Demand is real but smaller than the US.**

- Vendor estimates of European GPU rental spend in 2026 range from $1.1bn to $2.2bn. Treat these as low-confidence.
- The EU's AI gigafactories call opened on 30 July 2026 and closed on 12 November, for up to seven sites with more than €20bn of expected private investment. Selection is due in early 2027 and operation within 18 months of that. These sites are future suppliers and are no help before 2028. [EuroHPC, 30 July 2026](https://www.eurohpc-ju.europa.eu/eurohpc-joint-undertaking-launches-ai-gigafactories-call-2026-07-30_en)
- The 19 EU AI Factories give startups free research compute and direct production workloads to commercial clouds. They compete for early-stage users and create overflow demand once a company moves to production.
- The UK's public cloud framework, worth up to £14bn over four years from August 2026, allows smaller firms to reach buyers through resellers. No GPU-specific category was found. Public bodies otherwise allocate compute directly, so an intermediary has to be a listed supplier or a subcontractor.

**Regulation shapes the product.**

- **Data Act.** Customers can already switch cloud providers on two months' notice, and switching and data-exit charges are banned from 12 January 2027. Fixed terms with proportionate early-exit fees survive. This lowers the cost of moving a workload to a second supplier. Whether bare-metal GPU rental counts as a covered service is unsettled and needs counsel.
- **Sovereignty certification.** There is still no EU-wide scheme. France's SecNumCloud and Germany's C5 apply nationally, so supplier qualification has to be tracked country by country. That is tedious work buyers will pay someone else to do.
- **Handling money.** In the UK and EU a two-sided marketplace that holds buyer funds generally needs payment authorisation or must act through a licensed firm. The agency design already has the supplier invoice the buyer directly, which avoids this.
- **Forward contracts.** No European or UK regulator has said how compute contracts are classified under financial rules. Physical delivery to a named user stays the only contract form until counsel has a written answer.
- **AI Act.** Nothing found places duties on a compute intermediary.

**Competition.** Compute Exchange lists the EU as a region. Fluence runs auctions with European listings, and a London broker and a London index have launched. No Europe-based reserved-capacity venue with verified volume was found, and Ornn publishes no European index.

**Where to base it.** London for the commercial team, English-law contracts and commodity-broking talent, with an EU company in Dublin or Amsterdam for EU buyers and public-sector work. First delivery cells: the Nordics for price-sensitive training jobs, and Germany for enterprises that need data kept in-country.

## Asia-Pacific

**India: first demand market, Year 2.** The government's IndiaAI programme has listed about 38,000 GPUs from 14 providers at subsidised rates near ₹65 per GPU-hour, with winning bids in its price rounds averaging about ₹115. E2E Networks lists commercial H100 capacity at ₹379. That gap, roughly three to one, means commercial street pricing is opaque and negotiable, which is where a procurement agent earns its fee. Blackwell-class capacity is tight: E2E's is near its ceiling and Yotta's large cluster is late. India is not on the new US licence list. The obstacles are specific. The public programme requires bidders to own at least 512 accelerators at one Indian site, so Switchboard cannot serve it directly. The public rate anchors what buyers expect to pay. Pooling buyer funds before paying suppliers would need payment-aggregator authorisation from the central bank, so direct supplier invoicing is the only practical design. Sell to commercial buyers with a deadline the subsidised queue cannot meet. [IndiaAI price list](https://compute.indiaai.gov.in/pricelist) · [E2E pricing](https://www.e2enetworks.com/pricing.md)

**Japan: second demand market.** Prices are high. Sakura Internet lists H100 at about ¥990 per hour and hyperscalers in Tokyo charge roughly twice that, according to a vendor comparison. The economy ministry has subsidised five domestic operators, led by Sakura and KDDI, and SoftBank's Blackwell cloud opened commercially in October 2026. Japanese payment rules revised in June 2026 include explicit exemptions for escrow and platform operators. Buying is relationship-led, so entry needs a local partner or senior local hire. Japan is untouched by the November rule's destination list.

**Singapore and Malaysia: supply source and legal base.** Johor has roughly 0.8 to 1.1 GW of data-centre capacity live with very low vacancy, and analysts cited in the press estimate that 30% to 45% of Malaysian capacity is linked to Chinese tenants. Since 19 November, new chips for both countries need a US licence, Malaysia is investigating a suspected diversion case, and Singapore is prosecuting another. Capacity already installed that has lost its tenants needs Western buyers. Switchboard can place US and European buyers there if it carries a complete ownership file for each one. Singapore remains the best regional holding and contracting location, with settlement through a licensed payment partner.

**Australia: watch.** NVIDIA announced a 2 GW programme with eight operators in September 2026, but Sharon AI has about 1,000 GPUs live against 68,000 planned and Firmus about 42 MW against 1.6 GW. No dedicated public compute budget was found. Revisit when live capacity and a named buyer base exist.

**South Korea, Taiwan, Indonesia: not planned.** Korea's government buys directly from large domestic operators: a ₩2.1tn award for 9,704 GPUs went to Naver Cloud, Samsung SDS and Elice in June 2026. Taiwan and Indonesia have too little rentable capacity.

## The Gulf

**Supply relationships only, no local market before Year 3.** The announcements are the largest in the world and the live, rentable capacity is small.

- **Saudi Arabia.** Humain's October 2026 agreement with NVIDIA covers up to 84 MW and about 27,000 GPUs. Only 14 MW starts in late 2026. Of the 70 MW planned for mid-2027, 50 MW is dedicated to one unnamed US client. [The National, 22 October 2026](https://www.thenationalnews.com/future/technology/2026/10/22/saudi-arabias-humain-expands-nvidia-deal-with-84mw-ai-computing-plan/)
- **UAE.** The first 200 MW of the OpenAI-linked campus was targeted for 2026 with no official confirmation that it is live. Reuters reported in September 2026 that the UAE is redesigning its 5 GW campus into dispersed, hardened sites after Iranian attacks damaged cloud facilities in the region earlier in the year.
- **Export controls.** A July 2026 US rule lets UAE government agencies, two named local AI companies and subsidiaries of certain US hyperscalers receive advanced chips without a licence. Every other end user needs one. Saudi access rests on individual licences. [Morgan Lewis, 21 July 2026](https://www.morganlewis.com/pubs/2026/07/bis-upgrades-uae-export-control-status-with-ai-chip-access-limited-to-approved-entities)
- **Market structure.** A few state-linked suppliers sell bilaterally to a few anchor tenants. That leaves little for a neutral intermediary to do. The realistic role is placing approved Western buyers on Gulf capacity once it is verifiably live, through the approved operators.

## Mainland China

Excluded. China has its own state-run computing-power trading system: a national scheduling platform, regional platforms run by local state-owned companies, and carrier networks. Guizhou's platform reports about RMB 2.7bn traded among 33 providers and 401 buyers. Operating rights sit with state-owned companies, foreign ownership of cloud licences is capped at 50% outside four pilot zones, state-funded projects must use domestic chips, and serving China-headquartered buyers anywhere else now triggers the US end-use rule. The system is worth studying as a model of public compute trading. It is not a market Switchboard can enter.

## Latin America and Africa

Not planned. Brazil has a national AI plan of about R$23bn over four years and a new tax regime for data centres, but only 54 MW of its largest announced campus is firm and Brazil is now a US licence-required destination. Mexico and Chile have little rentable GPU supply. In Africa, Cassava's Cape Town site of 2,000 to 3,000 GPUs is reported full, and nothing is deployed in Nigeria or Kenya.

## Legal structure

| Entity | Purpose | Timing |
|---|---|---|
| US company (Delaware) | Parent, US and Canadian contracts | Now |
| UK company, London | European commercial team, English-law contracts | Month 4 to 6 |
| EU company, Dublin or Amsterdam | EU buyers, public-sector subcontracting, EU data processing | Month 9 to 12 |
| Singapore company | Asia-Pacific holding and contracting | Year 2 |
| Indian subsidiary | Rupee invoicing and local tax registration | Year 2 |
| Japanese subsidiary or partner | Local contracting | Year 2 to 3 |

In every country the default is the same as in the US: the supplier invoices the buyer, Switchboard invoices the supplier for its fee, and Switchboard never holds client money. Where a buyer needs a single payee, use a locally licensed payment partner. Take written legal advice in each jurisdiction on payments, tax, export controls, data location and whether a forward reservation could be treated as a financial instrument before the first order there.

## What the global plan costs

The international build adds about 25 staff by Year 5 and $3.8m a year of legal, compliance, office and market-entry cost. It lifts the base-case equity requirement from $65m to $100m and pushes the first profitable year's margin close to zero. The volume forecast is unchanged: the same Year 5 volume is now expected from three regions, because the US alone is too contested to carry it. The detail is in the [capital plan](capital-model.md).

## Confidence and gaps

- **Verified against primary or first-hand sources:** the November US rule (law-firm summary of the rule), the UAE rule, Deutsche Telekom's launch, the EU gigafactories call, Humain's NVIDIA agreement, the Canadian fund size, Silicon Data's regional prices, and the index levels.
- **Secondary sources only:** European and Nordic live-versus-announced megawatts, European lead times, India bid averages, Japanese prices and subsidies, Malaysian capacity and China-linked share, Korean awards, Chinese platform volumes, and African and Latin American capacity. Each needs confirmation before it supports a hiring or entity decision.
- **Not found:** utilisation data for Europe, regional prices for reserved clusters or Blackwell chips, any Gulf market-size estimate, whether Gulf or EU public procurement admits intermediaries, and any regulator's classification of compute forwards in the UK, EU, Singapore or the Gulf.
