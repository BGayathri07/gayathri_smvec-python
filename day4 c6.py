n=123
org=n
rev=0
while n>0:
    digit=n%10
    rev=rev*10+digit
    n//=10
print(rev)
if(rev==org):
    print("palindrome")
else:
    print("not palindrome")

