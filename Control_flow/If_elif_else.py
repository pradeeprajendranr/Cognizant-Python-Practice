def grade_score(mark):
    if not isinstance(mark,(int,float)):
        print("Invalid")
        return
    if mark<0 or mark>100:
        print("The mark must be between 0 and 100")
        return
    print(f"Score: {mark}",end="")
    if mark>=80:
        print("Grade: A")
    elif mark>=60:
        print("Grade: B")
    else:
        print("Grade: c")
    
mark = int(input("Enter the mark: "))
grade_score(mark)