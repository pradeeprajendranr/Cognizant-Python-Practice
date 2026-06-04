def evenorodd(num):
    if not isinstance(num , int):
        print("invalid")
        return
    """if num%2==0:
        print(f"{num} is an even number.")
    else:
        print(f"{num} is an odd number.")"""
    if(num&1)==0:
        print(f"{num} is an even number.")
    else:
        print(f"{num} is an odd number.")

i=int(input("Enter a number: "))
evenorodd(i)