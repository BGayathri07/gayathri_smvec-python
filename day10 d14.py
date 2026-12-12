n=int(input())
s=set()
s1=set()
for i in range(n):
    v=int(input())
    if v==0:
        s.add(i)
        
    else:
        s1.add(i)
print(s)
print(s1)
r=s.difference(s1)
print(sorted(r))
    
