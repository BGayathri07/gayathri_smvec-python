e=set()
e2=set()
m=int(input())

for i in range(m):
    v=int(input())
    e.add(v)
m1=int(input())
for i in range(m1):
    v1=int(input())
    e2.add(v1)
c=e.symmetric_difference(e2)
print(sorted(c))


