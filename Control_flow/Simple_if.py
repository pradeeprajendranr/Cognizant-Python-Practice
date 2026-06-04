def mark_pass(mark):
    if not isinstance(mark,(int,float)):
        print("Invalid")
        return
    if mark < 0 or mark > 100:
        print("Marks must be between 0 and 100")
        return
    if mark>=75:
        print("pass")
    else:
        print("fail")

mark = int(input("Enter the mark: "))
mark_pass(mark)