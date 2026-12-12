n=int(input("no of product"))
s={}
for i in range(n):
    product,price=input().split()
    s[product]=int(price)
update_product,new_price=input().split()


if update_product in s:
        s[update_product]=int(new_price)
else:
        print("product not found")
for product,price in s.items():
    print(product+ ":",price)
