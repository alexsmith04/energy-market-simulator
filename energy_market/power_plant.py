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