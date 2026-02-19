from dataclasses import dataclass
from typing import Dict, List

@dataclass(frozen=True)
class DispatchResult:
    dispatch_plan: dict
    clearing_price: float


@dataclass(frozen=True)
class PlantFinancialResult:
    name: str
    output_mw: float
    revenue: float
    cost: float
    profit: float


@dataclass(frozen=True)
class MarketFinancialSummary:
    plant_results: List[PlantFinancialResult]
    clearing_price: float
    total_revenue: float
    total_cost: float
    total_profit: float