old=[]
m=int(input())
for i in range(m):
    value=int(input())
    old.append(value)
print(old)
z=[]
p=[]
n=[]
for i in old:
    
    if i==0:
        z.append(i)
    elif i>0:
        p.append(i)
    else:
        n.append(i)
print(z)
print(n)
print(p)
