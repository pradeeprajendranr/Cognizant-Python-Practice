def break_statement(num1,num2):
    if not isinstance(num1,int) or not isinstance(num2,int):
        print("Invalid input")
        return
    if num1<0 or num2<0:
        print("Negative numbers not allowed")
        return
    for i in range(num1,num2,1):
        if i%2 == 0:
            break
        print(i)

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))  
break_statement(num1,num2)