balance=20000
option=int(input())
match option:
    case 1:
        print("deposit money")
    case 2:
        withdrawl=int(input())
        while withdrawl>0:
            if balance>withdrawl:
            
                print("withdrawl money")
                break
            else:
                print("insufficicent")
    case 3:
        print("check balance")
    case _:
        print("exit")
