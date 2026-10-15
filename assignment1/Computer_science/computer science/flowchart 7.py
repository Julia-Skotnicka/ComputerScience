user= input ("Enter your username: ")
password= input ("Enter your password: ")
if user=="admin":
    if password=="admin123":
        print("Access granted")
    else:
        print("Incorrect password")
else:
    print("Incorrect username")
        
