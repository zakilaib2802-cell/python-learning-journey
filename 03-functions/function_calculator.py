
def main():
    print("""=================== Calculator ===================
=============== Menu ===============
1.Addition
2.Subtraction
3.Multiplication
4.Division
""")

    operator = input("operator (+, -, *, /):")
    num1 = float(input("First number:"))
    num2 = float(input("Second number: "))

    match operator:
        case "+":
            result = add(num1, num2)
            print(f"{num1} + {num2} = {result}")

        case "-":
            result = subtract(num1, num2)
            print(f"{num1} - {num2} = {result}")


        case "*":
            result = multiply(num1, num2)
            print(f"{num1} * {num2} = {result}")

        case "/":
            if num2 != 0: 
                result = divide(num1, num2)
                print(f"{num1} / {num2} = {result}")
            else:
                print("Error: cannot divide by 0")
        

        case _:
            print("Error: invalid operator !")
    
    print("====================================================")


def add(num1, num2):
    return num1 + num2

def subtract(num1, num2):
    return num1 - num2

def multiply(num1, num2):
    return num1 * num2

def divide(num1, num2):
    return num1 / num2

main()            


