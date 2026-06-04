def oddoreven(num):
    if not isinstance(num,int):
        print("invalid input")
        return
    if num%2==0:
        print(f"{num} is even")
    else:
        print(f"{num} is odd")

num=8
oddoreven(num)


#This is for user input
"""num = input("Enter a number: ")
if num.isdigit():  
    oddoreven(int(num))
else:    
    print("Invalid input")"""