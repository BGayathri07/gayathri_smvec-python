n=int(input())
m=int(input())
for i in range(1,n+1):
    print("table",i)
    for j in range(1,m+1):
        print(i,"X",j,"*",i*j)
    print()
