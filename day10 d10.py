s= set()
s2=set()
m=int(input())

for i in range(m):
    v=int(input())
    s.add(v)
m1=int(input())
for i in range(m1):
    v1=int(input())
    s2.add(v1)
r=s.difference(s2)
print(sorted(r))
