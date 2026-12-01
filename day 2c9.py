n=int(input("enter :"))
l_limit=int(input("enter lower limit:"))
h_limit=int(input("enter higher limit:"))
digit = n>=l_limit and n<=h_limit
print(digit)

a=int(input("enter a:"))
b=int (input("enter b:"))
while b!=0:
a,b=b,a%b
gcd=a
result=gcd==1
print(result)


