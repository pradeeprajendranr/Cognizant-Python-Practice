def basic_try_except(a,b):
    try:
        c=a/b
        print("The result is ",c)
    except ZeroDivisionError:
        print("Cannot divide by zero")

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))  
basic_try_except(num1,num2)