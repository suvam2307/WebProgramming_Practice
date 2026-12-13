import sys
try:
    x=int(input("Enter a number: "))
    y=int(input("Enter another number: "))
except ValueError:
    print("Error: Please enter valid numbers.")
    sys.exit(1)
try:
    result=x/y
    print(f"The result of {x} divided by {y} is: {result}")
except ZeroDivisionError:
    print("Error: Division by zero is not allowed.")
    sys.exit(1)