exp=int(input("enter experience:"))
rating=int(input("enter rating:"))
attendance=int(input("enter attendance:"))
result= exp>= 5 and rating >=8 and attendance>=90

print("receive bonus"*result)
