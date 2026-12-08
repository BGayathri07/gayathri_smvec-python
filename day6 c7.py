n=int(input("no of products"))
m=int(input("no of days"))

for i in range(n):
    sale=0
    print("product",i)
    p=input("product name:")
    for j in range(m):
        print ("day",j,end = " " )
        q=int(input("quantity:"))
        sale+=q
    print("total sale:",sale)
    
