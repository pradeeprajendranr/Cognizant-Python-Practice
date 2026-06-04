def count_reverse(num):
    if not isinstance(num,int):
        print("Invalid input")
        return
    if num<0:
        print("NO negative numbers allowed")
        return
    while num>0:
        print(num)
        num-=1
num = int(input("Enter a number: "))
count_reverse(num)