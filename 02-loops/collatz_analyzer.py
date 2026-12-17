# ======================================= Collatz analyzer =======================================
print("============================= Collatz analyzer =============================")

# Ask the user to enter a positive integer
number = int(input("Starting number: "))

# find and display the largest number encountered
largest_number = number

# Count how many steps are required to reach 1.!
even_steps = 0
odd_steps = 0

# Reject numbers less than or equal to zero
if number > 0:
    #Generate and display the entire Collatz sequence
    print(f"Sequence:\n{number}→", end = '')
    while number != 1:
        largest_number = max(largest_number, number) 
        if number % 2 == 0:
            number = number // 2
            even_steps += 1
        else:
            number = number * 3 + 1
            odd_steps += 1
        if number == 1:
            print(f"{number}", end = '')
            odd_steps += 1
        else:    
            print(f"{number}→", end = '')
    print()

    print(f"Even steps: {even_steps}")
    print(f"Odd steps: {odd_steps }")
    print(f"Total steps: {even_steps + odd_steps }")
    print(f"Largest number: {largest_number}")
else:
    print("Error: You entered a number less than or equal to zero !")
print("\n==========================================================")
