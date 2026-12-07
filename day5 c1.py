n=int(input("enter n"))
digit=int(input("enter didgit"
                ))
count=0
for i in range(1,n+1):
    d=n%10
    if d==digit:
        count+=1
    n//=10
print(count)
    
