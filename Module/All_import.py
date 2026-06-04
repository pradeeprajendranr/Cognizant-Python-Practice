from math import *
def Math_operations(num):
    if not isinstance(num,(int,float)):
        print("Invalid input")
        return
    if num<0:
        print("Number must be non-negative")
        return
    print(f"2 Power of {num} is {pow(2,num)}\n")
    print(f"Square root of {num} is {sqrt(num):.2f}")

num = float(input("Enter a number: "))
Math_operations(num)