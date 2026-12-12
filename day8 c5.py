n=[]
m=int(input("size:"))
for i in range(m):
    value=int(input())
    n.append(value)
new=[]
for i in n:
    if  n.count(n[i])==1:
        new.append(i)
    elif i not in new:
        new.append(i)
print(new)
