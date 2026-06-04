def get_age(age):
    print(f"Next year you'll be {age+1}")

age=input("Enter the Age: ")
if not age.isdigit():
    print("Invalid input")
else:
    get_age(int(age))