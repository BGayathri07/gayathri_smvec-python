n=[]
m=int(input())
for i in range(m):
    v=(input())
    n.append(v)
b=["toy","chocolates"]
n.extend(b)
print("after update:",n)
n.remove("toy")
print("atfter removing:",n)
for i in n:
    n[2]="doll"
print("after update:",n)

