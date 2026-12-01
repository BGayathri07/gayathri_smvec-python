n=int (input("enter:"))
print(("3 digit","2 digit")[n>=10 and n<=99])

m=int(input("enter m:"))
print((" non leap year"," leap year")[m%4==0 or m%400==0 and m%!=0])
