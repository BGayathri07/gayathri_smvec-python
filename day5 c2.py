n=int(input("enter n:"))
sum=0
org=n
for i in range(1,n+1):
    d=n%10
    sum=sum+d
    n//=10
if org%sum==0:
    print("harshad number")
else:
    print("not harshad")
