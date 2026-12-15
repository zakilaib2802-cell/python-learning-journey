#=============================== Unit Converter ===============================

print("====================== Unit Converter ======================")
print("=========================== Menu ===========================")
print(f"""1. Kilometers → Miles
2. Miles → Kilometers
3. Meters → Centimeters
4. Centimeters → Meters
""")
choice = int(input("Select a conversion (1-4): "))
match choice:

    case 1: # Kilometers → Miles
        distance = float(input("Enter a distance (km): "))
        if distance < 0:
            print("Error: negative distance!")
        else:
            miles = distance * 0.621371
            print(f"{distance} km = {miles:g} miles")

    case 2: # Miles → Kilometers
        distance = float(input("Enter a distance (miles): "))
        if distance < 0:
            print("Error: negative distance!")
        else:
            kilometers = distance * 1.60934
            print(f"{distance} miles = {kilometers:g} km")        

    case 3: # Meters → Centimeters
        distance = float(input("Enter a distance (m): "))
        if distance < 0:
            print("Error: negative distance!")
        else:
            centimeters = distance * 100
            print(f"{distance} m = {centimeters:g} cm")

    case 4: # Centimeters → Meters
        distance = float(input("Enter a distance (cm): "))
        if distance < 0:
            print("Error: negative distance!")
        else:
            meters = distance / 100
            print(f"{distance} cm = {meters:g} m")

    case _:
        print("Error: Unsupported conversion! choose between (1-4)")
