"""Switchboard five-year financing sensitivity. Python 3, no dependencies.

Run python3 capital_model.py or use --csv to export the monthly model to stdout.
All monetary calculations are in nominal USD. Years contain 12 equal months.
"""
import argparse
import csv
import math
import sys
from dataclasses import dataclass


# Y1 through Y5, measured from funding close. People are annual-average FTE.
BUYERS_AT_YEAR_END = [24, 64, 132, 250, 390]
GPUS_PER_BUYER = [24, 46, 68, 90, 115]  # continuous billable GPU equivalents
QUALIFIED_GPUS = [1200, 4800, 14000, 34000, 70000]  # available each planning year
PRICE = [3.20, 3.05, 2.90, 2.75, 2.65]  # weighted invoice per GPU-hour
MAKER_GMV_SHARE = [0, 0, 0.05, 0.10, 0.15]
PLATFORM_ADOPTION = [0, 0.20, 0.30, 0.35, 0.40]
FTE_TECH = [13, 27, 43, 62, 80]
FTE_COMMERCIAL = [7, 16, 28, 42, 58]
FTE_RISK_GA = [4, 10, 18, 28, 38]
TECH_COST = 250000
COMMERCIAL_COST = 220000
RISK_GA_COST = 210000
# Fixed non-payroll budgets, millions. Excludes variable job delivery.
LAB_CLOUD = [0.9, 1.5, 2.4, 3.2, 4]
SECURITY_LEGAL = [1.6, 2.8, 3.6, 4.4, 5.4]
SALES_ENABLEMENT = [0.8, 1.8, 3.3, 5, 7]
GENERAL = [0.8, 1.6, 2.4, 3.3, 4.2]
IMPLEMENTATION_CAPEX = [0.3, 0.5, 0.8, 1, 1.3]
M = 1_000_000


@dataclass(frozen=True)
class Case:
    name: str
    buyers: float = 1
    price: float = 1
    agency_fee: float = .08
    maker_fill: float = .93
    buyer_days: int = 45
    credit_bps: int = 20


CASES = [
    Case('Base'),
    Case('Downside', .55, .80, .055, .78, 75, 80),
    Case('Upside', 1.30, 1.05, .085, .96, 35, 15),
]


def model(case):
    months = []
    cash_generated = 0
    for m in range(60):
        y, i = divmod(m, 12)
        start = BUYERS_AT_YEAR_END[y-1] if y else 0
        buyers = (start + (BUYERS_AT_YEAR_END[y]-start)*(i+.5)/12) * case.buyers
        offered = QUALIFIED_GPUS[y]*730  # 8760 hours divided over 12 months
        hours = min(buyers*GPUS_PER_BUYER[y]*730, offered*.75)
        price = PRICE[y]*case.price
        gmv = hours*price
        maker = gmv*MAKER_GMV_SHARE[y]
        agency = gmv-maker
        fee = agency*case.agency_fee
        # Price for a fully committed block in base dollars persists in each shock.
        supplier_cost = maker/price/case.maker_fill*PRICE[y]*.80
        maker_margin = maker-supplier_cost
        subscriptions = buyers*PLATFORM_ADOPTION[y]*60_000/12
        net = fee+maker_margin+subscriptions
        # Rates cover settlement, variable metering & support, SLA and credit losses.
        variable = gmv*(.002+.006+.0035+case.credit_bps/10_000)
        contribution = net-variable
        payroll = (FTE_TECH[y]*TECH_COST + FTE_COMMERCIAL[y]*COMMERCIAL_COST +
                   FTE_RISK_GA[y]*RISK_GA_COST) * 1.03**y / 12
        fixed = sum(v[y] for v in (LAB_CLOUD, SECURITY_LEGAL, SALES_ENABLEMENT, GENERAL))*M/12
        op = contribution-payroll-fixed
        capex = IMPLEMENTATION_CAPEX[y]*M/12
        # Rolling steady-run-rate exposure at month-end. Gross agency invoices
        # settle directly with suppliers or through a payments partner.
        daily = 12/365
        fee_ar = (fee+subscriptions)*daily*case.buyer_days
        maker_ar = maker*daily*case.buyer_days
        maker_ap = supplier_cost*daily*15
        wc = fee_ar+maker_ar-maker_ap
        # Finance up to 70% of principal receivables; conservatively cap advance at net gap.
        draw = min(.70*maker_ar, max(0, maker_ar-maker_ap))
        interest = draw*.10/12
        # Ring-fence cash for largest net credit line plus 30 days of unmatched
        # purchases, assuming 85% signed offtake, and extra 2% replacement uplift
        # on one month of all maker sales. Scenario keeps same governance reserve.
        reserve = (1*M + supplier_cost*.15 + maker*.02) if maker else 0
        cash_generated += op-capex-interest
        equity_used = -cash_generated+wc-draw+reserve
        months.append(dict(month=m+1, year=y+1, buyers=buyers, hours=hours, gmv=gmv,
            agency_fee=fee, maker_gmv=maker, supplier_cost=supplier_cost,
            maker_margin=maker_margin, subscriptions=subscriptions, economic_revenue=net,
            variable_cost=variable, contribution=contribution, payroll=payroll,
            fixed_nonpay=fixed, operating_result=op, capex=capex, interest=interest,
            wc=wc, draw=draw, reserve=reserve, equity_used=equity_used))
    return months


def metrics(rows):
    peak = max(rows, key=lambda r: r['equity_used'])
    # Positive prior months' cash generation is retained for later working capital.
    equity = math.ceil(peak['equity_used']*1.25/(5*M))*5*M
    line = math.ceil(max(r['draw'] for r in rows)*1.25/(5*M))*5*M
    return peak, equity, line


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--csv', action='store_true', help='emit monthly rows for all scenarios')
    args = parser.parse_args()
    writer = None
    for case in CASES:
        rows = model(case)
        if args.csv:
            if writer is None:
                writer = csv.DictWriter(sys.stdout, ['case', *rows[0]])
                writer.writeheader()
            writer.writerows(dict(case=case.name, **r) for r in rows)
            continue
        peak, equity, line = metrics(rows)
        print(f'{case.name}: peak equity need ${peak["equity_used"]/M:.2f}m in M{peak["month"]}; '
              f'budget ${equity/M:.0f}m equity + ${line/M:.0f}m revolver.')
        fields = ['hours', 'gmv', 'agency_fee', 'maker_margin', 'subscriptions',
                  'economic_revenue', 'variable_cost', 'contribution', 'payroll',
                  'fixed_nonpay', 'operating_result', 'capex', 'interest']
        print('Year  ' + ' '.join(fields))
        for y in range(5):
            yr = rows[y*12:(y+1)*12]
            print(y+1, ' '.join(f'{sum(r[k] for r in yr)/M:,.2f}' for k in fields))
        print('Year-end exposures (millions): wc, draw, reserve, equity used')
        for r in rows[11::12]:
            print(r['year'], *(round(r[k]/M, 2) for k in ['wc', 'draw', 'reserve', 'equity_used']))


if __name__ == '__main__':
    main()
