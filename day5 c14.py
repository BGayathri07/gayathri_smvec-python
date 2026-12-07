n=int(input("enter no of products"))
sum=0
for i in range(n):
    price=float(input("enter price:"))
    q=int(input("quantity:"))
    cost=price*q
   
    sum+=cost
print("final bill:",sum)
print("no of product purchased",n)
