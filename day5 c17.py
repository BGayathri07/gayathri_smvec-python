n=5
total=0
count=0
for i in range(n):
    s=int(input("enter salary:"))
    total+=s
    if s>=50000:
        count+=1
    if i==0:
        highest=s
        lowest=s
    else:
         if s>highest:
             highest=s
         if s<lowest:
             lowest=s
print("lowest",lowest)
print("highest",highest)
print("count",count)
a=total/n
print("avg",a)

            
