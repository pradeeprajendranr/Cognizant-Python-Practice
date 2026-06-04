def Greet_user(name):
    if not isinstance(name,str):
        print("invalid input")
        return
    if name.strip()==" ":
        print("Name cannot be empty")
        return
    if not name.isalpha():
        print("Name should only contain alphabets")
        return
    print(f"Hello, {name}! Welcome to python")

name = input("Enter the name: ")
Greet_user(name)