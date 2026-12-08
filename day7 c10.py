n=input()
for  i in n:
    if i.isupper():
        u=1
    if i.islower():
        l=1
    if i.isdigit():
        d=1
    if i.isalnum():
        s=1
if 1<=len(n)<=100 and u and l and s:
    print("valid")
else:
        print("invalid ")
        
