#============================= Electricity Bill =============================

print("==================== Electricity Bill ====================")

# Ask the user to enter their monthly electricity consumption in kWh:

consumption = float(input("Enter your monthly elec-consumption (kWh): "))

# Handling customer's bill:

if consumption >= 0:
    first_100 = 500
    next_100 = 800
    if consumption <= 100:
        first_100 = consumption * 5
        print(f"First 100 kWh: {first_100} DA")
        print(f"Total bill: {first_100} DA")

    elif 100 < consumption <= 200:
        next_100 = (consumption - 100) * 8
        print(f"First 100 kWh: {first_100} DA")
        print(f"Next 100 kWh: {next_100} DA")
        print(f"Total bill: {first_100 + next_100} DA")
    
    else:
        above_200 = (consumption - 200) * 12
        print(f"First 100 kWh: {first_100} DA")
        print(f"Next 100 kWh: {next_100} DA")
        print(f"Rmaining {consumption - 200} kWh: {above_200} DA")
        print(f"Total bill: {first_100 + next_100 + above_200} DA")

else:
    print("Error: consumption cannot be a negative value!")    
