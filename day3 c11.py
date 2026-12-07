a=input("enter user
        name:")
b=input("enter password:")
if(a=="student"):
    if(b=="student@123"):
        print("login successful")
    else:
        print("enter correct password")
else:
    print("enter correct username")
