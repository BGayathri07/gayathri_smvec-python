balance=10000
min_b=1000
amount=int(input())
if(amount>0):
    if(amount%100==0):
        if(balance>amount):
            if(min_b):
                print("eligible")
            else:
                print("no min balance")
        else:
            print(" in-sufficient")
    else:
        print("not a multiple of 100")
else:
    print("enter valid number")
print("remaining balance:",balance-amount)
