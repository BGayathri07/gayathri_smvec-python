year = int(input("enter:"))
print((" non leap year","leap year")[year%400==0 or (year%4 == 0 and year %100!=0)])
