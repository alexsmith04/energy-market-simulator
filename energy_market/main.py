from power_plant import PowerPlant
from dispatch import MeritOrderDispatcher
from settlement import MarketSettlement


plants = [
    PowerPlant('Wind', 50, 0),
    PowerPlant('Nuclear', 100, 10),
    PowerPlant('Gas', 80, 50),
]

demand = 120

dispatcher = MeritOrderDispatcher(plants)
dispatch_result = dispatcher.dispatch(demand)

settlement = MarketSettlement()
financial_summary = settlement.settle(plants, dispatch_result)

print(f'Clearing Price: £{financial_summary.clearing_price}/MWh')

for plant in financial_summary.plant_results:
    print(f'{plant.name}: 'f'Output={plant.output_mw} | 'f'Revenue=£{plant.revenue} | 'f'Cost=£{plant.cost} | 'f'Profit=£{plant.profit}')

print('Totals')
print(f'Total Revenue: £{financial_summary.total_revenue}')
print(f'Total Cost: £{financial_summary.total_cost}')
print(f'Total Profit: £{financial_summary.total_profit}')
