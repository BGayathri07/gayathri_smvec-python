n=[0,5,0,3,8,0,2,9]
z=[]
b=[]
for i in n:
    if i ==0:
        z.append(i)
    else:
        b.append(i)
b.extend(z)
print(b)
