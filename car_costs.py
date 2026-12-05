from dataclasses import dataclass
from enum import Enum

MONTHS_PER_YEAR = 12


class EnergyType(Enum):
    PETROL = "petrol"
    DIESEL = "diesel"
    ELECTRIC = "electric"


@dataclass(frozen=True)
class Car:
    name: str
    energy_type: EnergyType
    consumption: float              # litres or kWh per 100 km
    energy_price: float             # € per litre or kWh
    lease: float                    # € per month
    liability_insurance: float      # € per month
    comprehensive_insurance: float  # € per month
    maintenance: float              # € per year
    car_tax: float                  # € per year
    repair_fund: float              # € per year


@dataclass(frozen=True)
class CostSummary:
    annual_energy_cost: float
    monthly_energy_cost: float
    annual_cost: float
    monthly_cost: float
    cost_per_km: float


def calculate_costs(car: Car, annual_mileage: float) -> CostSummary:
    if annual_mileage <= 0:
        raise ValueError("annual_mileage must be greater than zero")

    annual_energy_cost = (annual_mileage / 100) * (car.consumption * car.energy_price)
    annual_cost = (
        annual_energy_cost
        + car.lease * MONTHS_PER_YEAR
        + car.liability_insurance * MONTHS_PER_YEAR
        + car.comprehensive_insurance * MONTHS_PER_YEAR
        + car.maintenance
        + car.car_tax
        + car.repair_fund
    )
    return CostSummary(
        annual_energy_cost=annual_energy_cost,
        monthly_energy_cost=annual_energy_cost / MONTHS_PER_YEAR,
        annual_cost=annual_cost,
        monthly_cost=annual_cost / MONTHS_PER_YEAR,
        cost_per_km=annual_cost / annual_mileage,
    )


def cheaper_of(cost_1: float, cost_2: float) -> int | None:
    if cost_1 < cost_2:
        return 1
    if cost_2 < cost_1:
        return 2
    return None
