def lenght_of_string(s):
    if not isinstance(s,str):
        print("Invalid input")
        return
    print("Length of the string is:",len(s))

s = input("Enter a string: ")
lenght_of_string(s)