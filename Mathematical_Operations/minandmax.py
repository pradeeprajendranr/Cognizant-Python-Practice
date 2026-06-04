def findminmax(list):
    if len(list)==0:
        print("List cannot be empty:")
        return
    if not all(isinstance(i,(int,float))for i in list):
        print("Invalid input")
        return
    print(f"Minimum value: {min(list)}")
    print(f"Maximum value: {max(list)}")

num = eval(input("Enter the list of numbers: "))
findminmax(num)