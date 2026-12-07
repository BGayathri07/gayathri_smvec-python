m=int(input())
p=int(input())
c=int(input())
total=m+p+c
print(total)
if(m>=60 and p>=50 and c>=50 and total>=180):
    print("eligble for addmission")
else:
    print("not eligble")
    
