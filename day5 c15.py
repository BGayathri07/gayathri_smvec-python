password="gayu@123"
count=0
while count <4:
    password_input=input()
    if password_input==password:
        print("login successfull")
        break
    else:
        print("incorrect")
        count+=1
if count==4:
    print("account locked")

          
