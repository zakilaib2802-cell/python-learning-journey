# ============================== Number Pattern ==============================

# 1. ask the user for positive number:
 
number = int(input("Enter a positive number: "))

# Generate number pattern:
# Increasing traingle:
if number > 0:
    for rows in range(1, number + 1):
        for columns in range(1, rows + 1):
            print(columns, end ='')
        print()    
    print()

    # Decreasing triangle
    for rows in range(number, 0, -1):
        for columns in range(1, rows + 1):
            print(columns, end ='')
        print()
    print()

    # Repeated number triangle:
    for rows in range(1, number + 1):
        for columns in range(1, rows + 1):
            print(rows, end ='')
        print()
else:
    print("Error: You entered  0 or negative number !")
