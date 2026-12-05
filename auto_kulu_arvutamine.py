################### Arvu küsimine, kontrollimine ja koma sisestuse korrektuur ###################
def ask_number(prompt):
    while True:
        try:
            user_input = input(prompt).strip().replace(",", ".")
            number = float(user_input)

            if number < 0:
                print("Arv ei tohi olla negatiivne!")
                continue
            return number
        except ValueError:
            print("Palun sisesta arv, näiteks 65 või 6,5 või 6.5!")

################### Peamenüü ###################
def main():
    car_data_entered = False
    car_data_entered_2 = False
    costs_calculated = False
    while True:
        print("\nAUTO KULUDE KALKULAATOR")
        print("1. Sisesta esimese auto andmed")
        print("2. Sisesta teise auto andmed")
        print("3. Määra aasta läbisõit")
        print("4. Näita autode kulusid")
        print("5. Võrdle autosid")
        print("0. Välju")
        choice = input("Sisesta valik: ").strip()

#################### Auto 1 Andmete sisestamine ###################
        if choice == "1":
            print("Sisesta esimese auto andmed: ")
            car_name = str(input("Auto 1 nimi:"))
            while True:
                energy_type = str(input("Energia liik (b/d/e):")).strip().lower()
                if energy_type == "b": 
                    energy_type = "Bensiin"
                    break 
                elif energy_type == "d": 
                    energy_type = "Diisel"
                    break
                elif energy_type == "e": 
                    energy_type = "Elekter"
                    break
                else: print("Vale valik :) Sisesta b, d või e")
            consumption = ask_number("Energia vajadus 100 km-le:")
            energy_price = ask_number("Energia hind: €/l või €/kWh: ")
            lease = ask_number("Liising €/kuu: ")
            liability_insurance = ask_number("Liikluskindlustus €/kuu: ")
            comprehensive_insurance = ask_number("Kaskokindlustus €/kuu: " )
            maintenance = ask_number("Aasta hooldus €/aasta: ")
            car_tax = ask_number("Automaks €/aasta: ")
            repair_fund = ask_number("Remondifond €/aasta: ")
            car_data_entered = True
            costs_calculated = False
################## Auto 2 andmete sisestamine ################

        elif choice == "2":
            print("Sisesta teise auto andmed: ")
            car_name_2 = str(input("Auto 2 nimi:"))
            while True:
                energy_type_2 = str(input("Energia liik (b/d/e):")).strip().lower()
                if energy_type_2 == "b": 
                    energy_type_2 = "Bensiin"
                    break 
                elif energy_type_2 == "d": 
                    energy_type_2 = "Diisel"
                    break
                elif energy_type_2 == "e": 
                    energy_type_2 = "Elekter"
                    break
                else: print("Vale valik :) Sisesta b, d või e")
            consumption_2 = ask_number("Keskmine energia kulu 100 km-le:")
            energy_price_2 = ask_number("Energia hind: €/l või €/kWh: ")
            lease_2 = ask_number("Liising €/kuu: ")
            liability_insurance_2 = ask_number("Liikluskindlustus €/kuu: ")
            comprehensive_insurance_2 = ask_number("Kaskokindlustus €/kuu: " )
            maintenance_2 = ask_number("Aasta hooldus €/aasta: ")
            car_tax_2 = ask_number("Automaks €/aasta: ")
            repair_fund_2 = ask_number("Remondifond €/aasta: ")
            car_data_entered_2 = True
            costs_calculated = False
################# Menüü 3 läbisõidu sisestus ja kulude arvestus ###############
        elif choice == "3":
            if not car_data_entered or not car_data_entered_2:
                print("Sisesta enne mõlema auto andmed!")
                continue
            annual_mileage = int(input("Auto läbisõit aastas: "))
            if annual_mileage <= 0:
                print("Läbisõit peab olema suurem kui null!")
                continue
################ Kulude kalkuleerimine ###################
            annual_energy_cost = (annual_mileage/100)*(consumption*energy_price)
            annual_cost = (annual_energy_cost)+(lease*12)+(liability_insurance*12)+(comprehensive_insurance*12)+(maintenance)+(car_tax)+(repair_fund)
            monthly_energy_cost = (annual_energy_cost/12)
            monthly_cost = (annual_cost/12)
            cost_per_km = (annual_cost/annual_mileage)
            annual_energy_cost_2 = (annual_mileage/100)*(consumption_2*energy_price_2)
            annual_cost_2 = (annual_energy_cost_2)+(lease_2*12)+(liability_insurance_2*12)+(comprehensive_insurance_2*12)+(maintenance_2)+(car_tax_2)+(repair_fund_2)
            monthly_energy_cost_2 = (annual_energy_cost_2/12)
            monthly_cost_2 = (annual_cost_2/12)
            cost_per_km_2 = (annual_cost_2/annual_mileage)
            costs_calculated =True

################# Menüü 4 Andmed ##########################
        elif choice == "4":
            if not car_data_entered or not car_data_entered_2:
                print("Sisesta enne läbisõit!")
                continue
            print ("\nAutode kulud: ")
            print ("-" * 74)
            print (f"{'Nimi: ':<35} {car_name:>18} {car_name_2:>18}")
            print (f"{'Energia liik':<35} {energy_type:>18} {energy_type_2:>18}")
            print (f"{'Keskmine energia kulu kuus':<35} {monthly_energy_cost:>18.2f} {monthly_energy_cost_2:>18.2f}")
            print (f"{'Liisingu kulu':<35} {lease:>18} {lease_2:>18}")
            print (f"{'Liikluskindlustus':<35} {liability_insurance:>18} {liability_insurance_2:>18}")
            print (f"{'Kaskokindlustus':<35} {comprehensive_insurance:>18} {comprehensive_insurance_2:>18}")
            print (f"{'Korraline aastahooldus':<35} {maintenance:>18} {maintenance_2:>18}")
            print (f"{'Automaks aastas':<35} {car_tax:>18} {car_tax_2:>18}")
            print (f"{'Remondifond':<35} {repair_fund:>18} {repair_fund_2:>18}")
            print ("-" * 74)
            print (f"{' Kogu kulu aastas':<35} {annual_cost:>18.2f} {annual_cost_2:>18.2f}" )
            print (f"{' Keskmine kuu kulu':<35} {monthly_cost:>18.2f} {monthly_cost_2:>18.2f}")
            print (f"{' Keskmine kilomeeteri kulu':<35} {cost_per_km:>18.2f} {cost_per_km_2:>18.2f}")

#################### Menüü 5 võrdlus ########################
        elif choice == "5":
            if not costs_calculated:
                print("Sisesta enne läbisõit!")
                continue
            equal = ("Võrdsed")
            print ("\nAutode võrdlus: ")
            print ("-" * 87)
            print (f"{'Nimi':<35} {car_name:>18} {car_name_2:>18} {'Soodsam on':>12}")
            print (f"{'Energia liik':<35} {energy_type:>18} {energy_type_2:>18}")
            if (monthly_energy_cost) > (monthly_energy_cost_2) : cheaper = (car_name_2)
            elif (monthly_energy_cost) < (monthly_energy_cost_2) : cheaper = (car_name)
            else: cheaper = equal
            print (f"{'Keskmine energia kulu kuus':<35} {monthly_energy_cost:>18.2f} {monthly_energy_cost_2:>18.2f} {cheaper:>12}")
            if lease > lease_2 : cheaper = (car_name_2)
            elif lease < lease_2 : cheaper = (car_name)
            else: cheaper = equal
            print (f"{'Liisingu kulu':<35} {lease:>18} {lease_2:>18} {cheaper:>12}")
            if liability_insurance > liability_insurance_2 : cheaper = (car_name_2)
            elif liability_insurance < liability_insurance_2 : cheaper = (car_name)
            else: cheaper = equal
            print (f"{'Liikluskindlustus':<35} {liability_insurance:>18} {liability_insurance_2:>18} {cheaper:>12}")
            if comprehensive_insurance > comprehensive_insurance_2 : cheaper = (car_name_2)
            elif comprehensive_insurance < comprehensive_insurance_2 : cheaper = (car_name)
            else: cheaper = equal
            print (f"{'Kaskokindlustus':<35} {comprehensive_insurance:>18} {comprehensive_insurance_2:>18} {cheaper:>12}")
            if maintenance > maintenance_2 : cheaper = (car_name_2)
            elif maintenance < maintenance_2 : cheaper = (car_name)
            else: cheaper = equal
            print (f"{'Korraline aastahooldus':<35} {maintenance:>18} {maintenance_2:>18} {cheaper:>12}")
            if car_tax > car_tax_2 : cheaper = (car_name_2)
            elif car_tax < car_tax_2 : cheaper = (car_name)
            else: cheaper = equal
            print (f"{'Automaks aastas':<35} {car_tax:>18} {car_tax_2:>18} {cheaper:>12}")
            if repair_fund > repair_fund_2 : cheaper = (car_name_2)
            elif repair_fund < repair_fund_2 : cheaper = (car_name)
            else: cheaper = equal
            print (f"{'Remondifond':<35} {repair_fund:>18} {repair_fund_2:>18} {cheaper:>12}")
            print ("-" * 87)
            if annual_cost > annual_cost_2 : cheaper = (car_name_2)
            elif annual_cost < annual_cost_2 : cheaper = (car_name)
            else: cheaper = equal
            print (f"{'Kogu kulu aastas':<35} {annual_cost:>18.2f} {annual_cost_2:>18.2f} {cheaper:>12}" )
            if monthly_cost > monthly_cost_2 : cheaper = (car_name_2)
            elif monthly_cost < monthly_cost_2 : cheaper = (car_name)
            else: cheaper = equal
            print (f"{'Keskmine kuu kulu':<35} {monthly_cost:>18.2f} {monthly_cost_2:>18.2f} {cheaper:>12}")
            if cost_per_km > cost_per_km_2 : cheaper = (car_name_2)
            elif cost_per_km < cost_per_km_2 : cheaper = (car_name)
            else: cheaper = equal
            print (f"{'Keskmine kilomeeteri kulu':<35} {cost_per_km:>18.2f} {cost_per_km_2:>18.2f} {cheaper:>12}")
     
################### Programmi lõpetamine  ###############
        elif choice == "0":
            print ("Programm lõpetatud.")
            break
        else:
            print("Vigane valik! Sisesta number 0–6.")

if __name__ == "__main__":
    main()   