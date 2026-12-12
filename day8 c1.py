n=[]
m=int(input("size"))
for i in range(m):
    value=int(input())
    n.append(value)
print("list",n)

n[0]=9
print("after update:",n)
n.pop(3)
print("delet element at 3rd index",n)
      
