n=int(input("enter the no of students"))
count_p=0
sum=0
total=0
for i in range(n):
    mark=int(input("enter :"))
    total+=mark
    if mark>=35:
        count_p+=1
    else:
        sum+=1
avg=total/n
print("TOtal mark:",total)
print("avg:",avg)
print("passed studdent:",count_p)
print("failed student:",sum)
    
