
#======================== Temperature Converter ========================

print("============ Temperature Converter ============\n")
print("============ MENU ============\n")
print(f"""1- Celsius → Fahrenheit
2- Fahrenheit → Celsius
3- Celsius → Kelvin""")

# 1.Ask the user for conversion:

choice = int(input("\nEnter a conversion (1-3): ")) 

# 2.Handling the user's choice:

match choice:
    case 1: # Celsius → Fahrenheit:
        celsius = float(input("Enter a temperature (°C): "))
        fahrenheit = (celsius * 9)/5 + 32
        print(f"{celsius}°C = {fahrenheit:g}°F")

    case 2: # Fahrenheit → Celsius:
        fahrenheit = float(input("Enter a temperature (°F): "))
        celsius = ((fahrenheit - 32)*5) / 9
        print(f"{fahrenheit}°F = {celsius:g}°C")

    case 3: # Celsius → Kelvin:
        celsius = Float(input("Enter a temperature (°C): "))
        kelvin = celsius + 273.15
        print(F"{celsius}°C = {kelvin}K")

    case _: # Unsupported conversion:
        print("Error: unsupported option! please choose between (1-3)")
