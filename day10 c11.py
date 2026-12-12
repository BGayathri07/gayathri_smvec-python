n=int(input())
d={}
for i in range(n):
      emp_id,dept=input().split()
      if dept in d:
          d[dept]+=1
      else:
          d[dept]=1
for dept,count in d.items():
    print(dept,":",count)
