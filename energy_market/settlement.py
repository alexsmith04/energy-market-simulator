from typing import List

from power_plant import PowerPlant
from results import DispatchResult, PlantFinancialResult, MarketFinancialSummary

class MarketSettlement:

    def settle(self, plants: List[PowerPlant], dispatch_result: DispatchResult):

        plant_results = []
        total_revenue = 0.0
        total_cost = 0.0

        for plant in plants:
            output = dispatch_result.dispatch_plan.get(plant.name, 0.0)

            revenue = output * dispatch_result.clearing_price
            cost = output * plant.marginal_cost
            profit = revenue - cost

            total_revenue += revenue
            total_cost += cost

            plant_results.append(PlantFinancialResult(name=plant.name, output_mw=output, revenue=revenue, cost=cost, profit=profit))

        total_profit = total_revenue - total_cost

        return MarketFinancialSummary(plant_results=plant_results, clearing_price=dispatch_result.clearing_price, total_revenue=total_revenue, total_cost=total_cost, total_profit=total_profit)