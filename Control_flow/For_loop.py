def count_for_loop(num):
    if not isinstance(num,int):
        print("Invalid input")
        return
    if num<0:
        print("Number must be non-negative")
        return
    for i in range(num):
        print(i+1)

num = int(input("Enter a number: "))
count_for_loop(num)