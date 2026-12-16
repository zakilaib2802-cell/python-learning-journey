#============================= Multiplication Table =============================

print("==================== Multiplication Table ====================")

# Ask the user for number:

number = int(input("Enter a number: "))

# Display the multiplication table for user's number from 1 to 10:

for i in range(1,11):
    print(f"{number} * {i} = {number * i} ")