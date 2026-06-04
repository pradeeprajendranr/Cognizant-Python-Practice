def display(x,y):
    if not isinstance(x,(int, float)) or not isinstance(y,(int,float)):
        print("invalid")
        return
    print(f"Coordinates are ({x},{y})")

x, y=map(float,input("Enter the coordinates (x,y): ").split())
display(x,y)