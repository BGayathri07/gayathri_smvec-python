a=input("do u have hall ticket yes/no?")
b=input("do u have id card yes/no/")
c=int(input("enter attendance:"))
if(a=="yes"):
    if(b=="yes"):
        if(c>=80):
            print("eligible for exam")
        else:
            print("appear in next sem")
    else:
        print("bring id card")
 
else:
        print("bring hall  tickect")
