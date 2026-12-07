choice=input()
quantity=int(input())
match choice:
    case "Pizza":
        print("total bill:",quantity*250)
    case "Burger":
        print("total bill:",quantity*120)
    case "sandwich":
        print("total bill:",quantity*100)
    case "Pasta":
        print("total bill:",quantity*180)
    case
    _:
        print("invalid")
