def Kg_to_pounds(weight):
    if not isinstance(weight,(int,float)):
        print("Invalid input")
        return
    pound = weight *  2.20462
    print(f"{weight} kg is equal to {pound:.2f} pounds.")

weight = input("Enter the weight in kg: ")
if weight.replace('.','',1).isdigit():
    Kg_to_pounds(weight)
          
else:
    print("Invalid input")

 