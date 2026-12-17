# ============================= Prime analyzer =============================

import math # Have the access to use square root

print("============ Prime analyzer ============")
# 1. ask the user for number:
number = int(input("Enter a posiive number: "))

# check whther the given number is prime or not 

# Method:
# 1. compute the sqrt of given number and round it
# 2. divise the given number with all numbers which they're smaller or equal to sqrt of g-number
# 3. if there's no divisor, i.e: the given number is prime!   

remainder = 0   # We will use it to determine if the number is prime or not

if number > 1:
    sq_number =  math.sqrt(number)
    for divisor in range(math.floor(sq_number), 1, -1): 
        print(divisor)
        if number > divisor and number % divisor == 0:
                remainder += 1

    if remainder == 0:
        print(f"{number} is prime !")
        
    else:
        print("Your number is not prime !")
        print("Divisors: ", end = '')
        for divisor in range(number - 1 , 1, -1):
            if number % divisor == 0:
                print(f"{divisor}", end =',')

else:
    print(f"{number} is not prime !")