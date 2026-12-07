from car_costs import Car, EnergyType

DEMO_ANNUAL_MILEAGE = 20000  # km

DEMO_CAR_1 = Car(
    name="Bensiiniauto",
    energy_type=EnergyType.PETROL,
    consumption=6.5,             # l per 100 km
    energy_price=1.65,           # € per l
    lease=280,                   # € per month
    liability_insurance=15,      # € per month
    comprehensive_insurance=45,  # € per month
    maintenance=300,             # € per year
    car_tax=120,                 # € per year
    repair_fund=400,             # € per year
)

DEMO_CAR_2 = Car(
    name="Elektriauto",
    energy_type=EnergyType.ELECTRIC,
    consumption=17,              # kWh per 100 km
    energy_price=0.18,           # € per kWh
    lease=380,                   # € per month
    liability_insurance=16,      # € per month
    comprehensive_insurance=60,  # € per month
    maintenance=150,             # € per year
    car_tax=50,                  # € per year
    repair_fund=250,             # € per year
)
