n=[]
m=int(input())
count_e=0
count_o=0
for i in range(m):
    value=int(input())
    n.append(i)
    if i%2==0:
        count_e+=1
    else:
        count_o+=1
print("even:",count_e)
print("odd:",count_o)
