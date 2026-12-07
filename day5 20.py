n=5
total=0
count=0
highest=-1
highest_product=""
z_product=[]
for i in range(n):
    product=input()
    quantity=int(input("Q:"))
    total+=quantity
    if quantity ==0:
        z_product.append(product)
        continue
    elif quantity<=5:
        count+=1
    else:
       
        if i==0:
            highest=quantity
        if quantity>highest:
            highest=quantity
            highest_product=product
print("total available stock",total)
print("stock below 5",count)
print("highest stock and product :",highest,highest_product)
print("product with zero quantity:",z_product)

