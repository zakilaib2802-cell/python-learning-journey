#============================ Grade Evaluator ============================

# Ask the user for grade:
grade = int(input("Enter a grade out of 100: "))

# Evaluate the grade and determine the corresponding result:

if 0 <= grade <= 100:
    if grade >=90:
        print(f"""Grade: {grade}
Letter Grade: A
Result: Passed!""")

    elif grade >=80:
        print(f"""Grade: {grade}
Letter Grade: B 
Result: Passed!""")

    elif grade >=70:
        print(f"""Grade: {grade}
Letter Grade: C 
Result: Passed!""")

    elif grade >=60:
        print(f"""Grade: {grade}
Letter Grade: D 
Result: Passed!""")

    else:
        print(f"""Grade: {grade}
Letter Grade: F 
Result: Failed!""")

else:
    print("Error: Grade must be between 0 and 100")



