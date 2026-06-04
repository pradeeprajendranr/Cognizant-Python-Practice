def billing(bill,person):
    if not isinstance(bill,(int,float)) or not isinstance(person,int):
        print("Invalid input")
        return
    total=bill//person
    print(f"Bill for each person: {total:.2f}")

bill=int(input("Enter the bill: "))
persons=int(input("Enter total number of the person:"))
billing(bill,persons)