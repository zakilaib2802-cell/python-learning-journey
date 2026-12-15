#================================== Calculator program ==================================

print("============ Calculator ============\n\n")

# Ask the user for two numbers and choosing one operator:

num1 = float(input("Enter the first number: "))     # Convert the user's input strings into floating-point numbers.    
num2 = float(input("Enter the second number: "))
operator = input("Enter supported operator (+, -, *, /): ")

# Handelling the user's choice :

match operator: 
    case '+': 
        result = num1 + num2
        print(f"{num1} + {num2} = {result}")

    case '-':
        result = num1 - num2
        print(f"{num1} - {num2} = {result}")
    
    case '*':
       result = num1 * num2
       print(f"{num1} * {num2} = {result}")

    case '/':
        if num2 == 0:
            print("Error: Division by zero is not allowed!")
        else:
            result = num1 / num2
            print(f"{num1} / {num2} = {result:g}")  # ':g' display the necessary float digits for the result            

    case _:
        print("unsupported operator! choose one of these operators (+, -, *, /)")


