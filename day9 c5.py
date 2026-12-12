p=["chocolate","toy","doll"]
q=[10,30,15]
b=["hair oil","water bottle","watch"]
q1=[0,2,0]
p.extend(b)
q.extend(q1)
print("after extend",p)
print("after stock extend:",q)

q[0]=20
print("after stock update",q)
for i in range(len(q)):
    
    if q[i]==0:
        print(p[i])
        

    
    
