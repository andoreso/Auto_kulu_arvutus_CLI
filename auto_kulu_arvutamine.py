import os
import sys

from car_costs import Car, EnergyType, calculate_costs, cheaper_of
from demo_data import DEMO_ANNUAL_MILEAGE, DEMO_CAR_1, DEMO_CAR_2

APP_TITLE = "AUTO KULUDE KALKULAATOR"
NOT_ENTERED = "sisestamata"
EQUAL = "Võrdsed"
LABEL_WIDTH = 34

# Use dict to display keys as readable letters
ENERGY_TYPE_KEYS = {"b": EnergyType.PETROL, "d": EnergyType.DIESEL, "e": EnergyType.ELECTRIC}
ENERGY_TYPE_LABELS = {
    EnergyType.PETROL: "Bensiin",
    EnergyType.DIESEL: "Diisel",
    EnergyType.ELECTRIC: "Elekter",
}

"""
ANSI escape sequences ala vim
\033[?1049h - CSI ? 1049(alt screen + cursor restore) h(set)
\033[?1049l - CSI ? 1049 l(reset)
\033[H\033[2J - CSI H (CUP cursor pos row 1 col 1) CSI 2(erease screen) J(Erease in displya 
"""
IS_TERMINAL = sys.stdout.isatty()
ENTER_ALT_SCREEN = "\033[?1049h"
LEAVE_ALT_SCREEN = "\033[?1049l"
CLEAR_SCREEN = "\033[H\033[2J"


def send_terminal_code(code):
    if IS_TERMINAL:
        sys.stdout.write(code)
        sys.stdout.flush()


def draw_header(title=None):
    """Clear the screen and draw the app title"""
    send_terminal_code(CLEAR_SCREEN)
    print(f"{APP_TITLE} – {title}" if title else APP_TITLE)
    print()


def wait_for_enter():
    print()
    input("Vajuta Enter, et naasta menüüsse...")


def parse_text(text):
    return text.strip()


def parse_amount(text):
    """A non-negative number; accepts both 6,5 and 6.5."""
    try:
        number = float(text.strip().replace(",", "."))
    except ValueError:
        raise ValueError("Palun sisesta arv, näiteks 65 või 6,5 või 6.5!") from None
    if number < 0:
        raise ValueError("Arv ei tohi olla negatiivne!")
    return number


def parse_mileage(text):
    mileage = parse_amount(text)
    if mileage == 0:
        raise ValueError("Läbisõit peab olema suurem kui null!")
    return mileage


def parse_energy_type(text):
    try:
        return ENERGY_TYPE_KEYS[text.strip().lower()]
    except KeyError:
        raise ValueError("Vale valik :) Sisesta b, d või e") from None


def format_value(value):
    """Show an entered value the way the user would expect to read it back."""
    if isinstance(value, EnergyType):
        return ENERGY_TYPE_LABELS[value]
    if isinstance(value, float):
        return str(value).removesuffix(".0")
    return value


CAR_FIELDS = [
    ("name", "Nimi", parse_text),
    ("energy_type", "Energia liik (b/d/e)", parse_energy_type),
    ("consumption", "Keskmine energia kulu 100 km-le", parse_amount),
    ("energy_price", "Energia hind €/l või €/kWh", parse_amount),
    ("lease", "Liising €/kuu", parse_amount),
    ("liability_insurance", "Liikluskindlustus €/kuu", parse_amount),
    ("comprehensive_insurance", "Kaskokindlustus €/kuu", parse_amount),
    ("maintenance", "Aasta hooldus €/aasta", parse_amount),
    ("car_tax", "Automaks €/aasta", parse_amount),
    ("repair_fund", "Remondifond €/aasta", parse_amount),
]

MILEAGE_FIELDS = [
    ("annual_mileage", "Auto läbisõit aastas (km)", parse_mileage),
]


def fill_form(title, fields):
    values = {}
    error = None
    while len(values) < len(fields):
        draw_header(title)
        for name, label, _ in fields[:len(values)]:
            print(f"{label + ':':<{LABEL_WIDTH}} {format_value(values[name])}")
        if error:
            print(error)

        name, label, parse = fields[len(values)]
        try:
            values[name] = parse(input(f"{label + ':':<{LABEL_WIDTH}} "))
            error = None
        except ValueError as exc:
            error = str(exc)
    return values

def show_costs(car_1, car_2, annual_mileage, compare):
    costs_1 = calculate_costs(car_1, annual_mileage)
    costs_2 = calculate_costs(car_2, annual_mileage)
    rows = [
        ("Keskmine energia kulu kuus", costs_1.monthly_energy_cost, costs_2.monthly_energy_cost),
        ("Liisingu kulu", car_1.lease, car_2.lease),
        ("Liikluskindlustus", car_1.liability_insurance, car_2.liability_insurance),
        ("Kaskokindlustus", car_1.comprehensive_insurance, car_2.comprehensive_insurance),
        ("Korraline aastahooldus", car_1.maintenance, car_2.maintenance),
        ("Automaks aastas", car_1.car_tax, car_2.car_tax),
        ("Remondifond", car_1.repair_fund, car_2.repair_fund),
        None,  # separator line
        ("Kogu kulu aastas", costs_1.annual_cost, costs_2.annual_cost),
        ("Keskmine kuu kulu", costs_1.monthly_cost, costs_2.monthly_cost),
        ("Keskmine kilomeetri kulu", costs_1.cost_per_km, costs_2.cost_per_km),
    ]
    width = 87 if compare else 74
    cheaper_name = {1: car_1.name, 2: car_2.name, None: EQUAL}

    def print_row(label, value_1, value_2, cheaper=""):
        line = f"{label:<35} {value_1:>18} {value_2:>18}"
        if compare:
            line += f" {cheaper:>12}"
        print(line.rstrip())

    draw_header("Autode võrdlus" if compare else "Autode kulud")
    print(f"Aasta läbisõit: {format_value(annual_mileage)} km")
    print("-" * width)
    print_row("Nimi", car_1.name, car_2.name, "Soodsam on")
    print_row("Energia liik", ENERGY_TYPE_LABELS[car_1.energy_type], ENERGY_TYPE_LABELS[car_2.energy_type])
    for row in rows:
        if row is None:
            print("-" * width)
            continue
        label, value_1, value_2 = row
        print_row(label, f"{value_1:.2f}", f"{value_2:.2f}", cheaper_name[cheaper_of(value_1, value_2)])
    wait_for_enter()

def describe_car(car):
    if car is None:
        return NOT_ENTERED
    return f"{car.name} ({ENERGY_TYPE_LABELS[car.energy_type]})"


def draw_main_menu(cars, annual_mileage, message):
    mileage_status = NOT_ENTERED if annual_mileage is None else f"{format_value(annual_mileage)} km"
    options = [
        ("1", "Sisesta esimese auto andmed", describe_car(cars[0])),
        ("2", "Sisesta teise auto andmed", describe_car(cars[1])),
        ("3", "Määra aasta läbisõit", mileage_status),
        ("4", "Näita autode kulusid", ""),
        ("5", "Võrdle autosid", ""),
        ("6", "Demo: elektriauto vs bensiin",""),
        ("0", "Välju", ""),
    ]
    draw_header()
    for key, label, status in options:
        print(f"{key}. {label:<30} {status}".rstrip())
    print()
    if message:
        print(message)


def run():
    cars = [None, None]
    annual_mileage = None
    message = None

    while True:
        draw_main_menu(cars, annual_mileage, message)
        choice = input("Sisesta valik: ").strip()
        message = None

        if choice in ("1", "2"):
            car_number = int(choice)
            values = fill_form(f"Auto {car_number} andmed", CAR_FIELDS)
            cars[car_number - 1] = Car(**values)
            message = f"Auto {car_number} andmed salvestatud."
        elif choice == "3":
            annual_mileage = fill_form("Aasta läbisõit", MILEAGE_FIELDS)["annual_mileage"]
            message = "Läbisõit salvestatud."
        elif choice in ("4", "5"):
            if cars[0] is None or cars[1] is None:
                message = "Sisesta enne mõlema auto andmed!"
            elif annual_mileage is None:
                message = "Sisesta enne läbisõit!"
            else:
                show_costs(cars[0], cars[1], annual_mileage, compare=(choice == "5"))
        elif choice == "6":
                show_costs(DEMO_CAR_1, DEMO_CAR_2, DEMO_ANNUAL_MILEAGE, compare=True)
        elif choice == "0":
            return
        else:
            message = "Vigane valik! Sisesta number 0–6."


def main():
    if IS_TERMINAL and os.name == "nt":
        os.system("")  # lets the classic Windows console understand the ANSI codes above
    send_terminal_code(ENTER_ALT_SCREEN)
    try:
        run()
    except (KeyboardInterrupt, EOFError):
        pass  # Ctrl+C / Ctrl+D quit
    finally:
        send_terminal_code(LEAVE_ALT_SCREEN)
    print("Programm lõpetatud.")


if __name__ == "__main__":
    main()
