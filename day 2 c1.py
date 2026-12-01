price = float(input("enter price:"))
quantity = int(input("enter quantity:"))
discount = float(input("enter discount:"))
total=price*quantity
dis=total*discount/100
final=total-dis
print("total price:",total)
print("discount price:",dis)
print(final)

