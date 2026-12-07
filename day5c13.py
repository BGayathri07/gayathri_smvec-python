n=int(input("enter no of house:"))
total=0
count=0
for i in range(n):
    units=int(input())
    total+=units
    if units>=300:
        count+=1
    if i==0:
        highest=units
        lowest=units
    else:
        if units>highest:
            highest=units
        if units<lowest:
            lowest=units

print("total:",total)
print(count)
print(highest)
print(lowest)
