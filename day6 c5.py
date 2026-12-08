n=int(input("enter no of student:"))
m=int(input("no of subject"))
count=0
for  i in range(n):
    print("student",i)
    for j in range(m):
        mark=int(input("m:"))
        count+=mark
    avg=count/m
    print("total:",count)
    print("avg",avg)
        
