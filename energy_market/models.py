from dataclasses import dataclass

@dataclass(frozen=True)
class PowerPlant:
    name:str
    capacity_mw: float
    marginal_cost: float

    def __post_init__(self):
        if not self.name:
            raise ValueError("PowerPlant name cannot be empty")
        if self.capacity_mw <=0:
            raise ValueError("Capacity must be more than 0")
        if self.marginal_cost < 0:
            raise ValueError("Marginal Cost must be 0 or more")
        
    def cost_for_output(self, mw):
        if mw < 0:
            raise ValueError("Output cannot be negative")
        if mw > self.capacity_mw:
            raise ValueError("Output exceeds capacity")
        return mw * self.marginal_cost
    
    def can_supply(self, mw):
        if mw < 0:
            raise ValueError("Output is less than 0")
        if mw > self.capacity_mw:
            return False
        return True
    
    def is_econmically_viable(self, price):
        if price < 0:
            raise ValueError("Price cannot be below 0")
        if price - self.marginal_cost >= 0:
            return True
        return False

@dataclass
class MeritOrderDispatcher:
    power_plants: list
    demand: float

    def dispatch(self):

        dispatch_plan = {}

        sorted_plants = sorted(self.power_plants, key=lambda plant: plant.marginal_cost)
        remaining_demand = self.demand
        
        for plant in sorted_plants:
            dispatch = min(plant.capacity_mw, remaining_demand)
            dispatch_plan[plant.name] = dispatch
            remaining_demand = remaining_demand - dispatch

            if remaining_demand <= 0:
                clearing_price = plant.marginal_cost
                break
        else:
            raise ValueError("Demand exceeds total available capacity")

        return dispatch_plan, clearing_price
