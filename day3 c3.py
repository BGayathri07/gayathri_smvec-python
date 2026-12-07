amount=int(input("enter:"))
if(amount>2000):
    result1=(amount)*5/100
    print("final:", amount -result1)
elif(amount>5000):
    result2=(amount)*10/100
    print("final:" ,amount -result2)
    
elif(amount>10000):
    result3=(amount)*20/100

    print("final:", amount -result3)
else:
    print("amount is less than 2000")

