def calculate_area(a,b):
    if not isinstance(a,int) or not isinstance(b,int):
        print("Invalid input")
        return
    c=a*b
    print("Area of the rectangle is:",c)

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))       
result = calculate_area(num1,num2)