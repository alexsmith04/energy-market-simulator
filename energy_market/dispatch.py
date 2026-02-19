from dataclasses import dataclass
from results import DispatchResult

@dataclass
class MeritOrderDispatcher:
    power_plants: list

    def dispatch(self, demand):

        dispatch_plan = {}

        sorted_plants = sorted(self.power_plants, key=lambda plant: plant.marginal_cost)
        remaining_demand = demand
        
        for plant in sorted_plants:
            dispatch = min(plant.capacity_mw, remaining_demand)
            dispatch_plan[plant.name] = dispatch
            remaining_demand = remaining_demand - dispatch

            if remaining_demand <= 0:
                clearing_price = plant.marginal_cost
                break
        else:
            raise ValueError("Demand exceeds total available capacity")

        return DispatchResult(dispatch_plan, clearing_price)