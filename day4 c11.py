n=int(input())
sum_e=0
sum_o=0
for i in range(1,n+1):
    if i%2==0 :
        sum_e+=i
    else:
        sum_o+=1
print("sum of even number:",sum_e)
print("sum of odd number:",sum_o)


