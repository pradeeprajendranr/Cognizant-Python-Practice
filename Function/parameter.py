def add(a,b):
    if not isinstance(a,int) or not isinstance(b,int):
        print("Invalid input")
        return
    print(a+b)

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))       
result = add(num1,num2)