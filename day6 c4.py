e=int(input("no of emp"))
count=0
for i in range(e):
    print("emp",i)
    for j in range(5):
        h=int(input("working hours"))
        count+=h
    print("total:",count)
