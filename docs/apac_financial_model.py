"""Illustrative USD millions; operating years begin with first paid transaction."""
from math import ceil

AU_BUYERS = [8, 20, 40, 60, 80]
APAC_BUYERS = [0, 6, 24, 60, 120]
US_BUYERS = [0, 0, 0, 20, 90]
AU_SPEND = [0.35, 0.60, 0.90, 1.10, 1.20]
APAC_SPEND = [0.0, 0.50, 0.80, 1.10, 1.50]
US_SPEND = [0.0, 0.0, 0.0, 1.20, 2.0]
ATTACHMENT = [0, 0.15, 0.20, 0.25, 0.30]
FTE = [20, 35, 55, 80, 110]
LOADED_PAY = [0.18, 0.185, 0.19, 0.195, 0.20]
FIXED_OTHER = [3.2, 4.8, 7.2, 10.4, 13.0]
CAPEX = [0.4, 0.6, 0.8, 1.1, 1.4]


def scenario(volume=1, fee=0.08, variable=0.0135):
    cumulative = 0
    rows = []
    for i in range(5):
        buyers = (AU_BUYERS[i] + APAC_BUYERS[i] + US_BUYERS[i]) * volume
        gmv = (AU_BUYERS[i] * AU_SPEND[i] + APAC_BUYERS[i] * APAC_SPEND[i]
               + US_BUYERS[i] * US_SPEND[i]) * volume
        commission = gmv * fee
        subscription = buyers * ATTACHMENT[i] * 0.06
        variable_cost = gmv * variable
        payroll = FTE[i] * LOADED_PAY[i]
        operating = commission + subscription - variable_cost - payroll - FIXED_OTHER[i]
        cumulative += operating - CAPEX[i]
        receivables = (commission + subscription) * 45 / 365
        equity_used = -cumulative + receivables
        rows.append((gmv, commission, subscription, variable_cost, payroll,
                     FIXED_OTHER[i], operating, CAPEX[i], receivables, equity_used))
    return rows


if __name__ == "__main__":
    for name, volume, fee, variable in [
        ("base", 1, .08, .0135), ("downside", .6, .06, .02),
        ("upside", 1.3, .085, .0135),
    ]:
        print(name)
        for year, row in enumerate(scenario(volume, fee, variable), 1):
            print(year, " ".join(f"{value:.3f}" for value in row))
        peak = max(row[-1] for row in scenario(volume, fee, variable))
        print("peak equity", round(peak, 3), "25% headroom rounded", ceil(peak * 1.25 / 5) * 5)
