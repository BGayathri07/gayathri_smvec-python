balance=10000
while True:
    option=input("option")
    match option:
        case "deposit":
            a=int(input("a"))
            final=balance+a
            print("after deposit",final)
        case "withdrawl":
            b=int(input("b"))
            final=balance-b
            print("after withdrawl" ,final)
        case _:
            print("invalid")
            
