def add_odd(num1,num2):
    if not isinstance(num1,int) or not isinstance(num2,int):
        print("Invalid input")
        return
    if num1<0 or num2<0:
        print("Negative numbers not allowed")
        return
    sum=0
    for i in range(num1,num2+1):
        if i%2 == 0:
            continue
        else:
            sum+=i
    print(f"The sum of odd number between {num1} and {num2} is: {sum}")

num1 = int(input("Enter the first number: "))
num2 = int(input("Enter the second number: "))  
add_odd(num1,num2)