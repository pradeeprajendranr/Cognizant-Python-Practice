def check_pass(admin,pawd):
    user = "admin"
    password = "pass123"
    if admin == "" or pawd == "":
        print("Username and password cannot be blank")
        return
    if admin == user:
        if pawd == password:
            print("Login successfull")
        else:
            print("Incorrect password")
    else:
        print("Incorrect username")

admin = input("Enter username: ")
passw = input("Enter password: ")       
check_pass(admin,passw)
