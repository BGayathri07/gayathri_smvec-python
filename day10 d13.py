n=int(input())
d1={}
for i in range(n):
    product,stock=input().split()
    d1[product]=int(stock)
m=int(input())
d2={}
for i in range(m):
     product,stock=input().split()
     d2[product]=int(stock)
d=d1.copy()

for product,stock in d2.items():
    if  product in d:
        d[product]+=stock
    else:
        d[product]=stock
for product,stock in d.items():
    print(product,":",stock)
