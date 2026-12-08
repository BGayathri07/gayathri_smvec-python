it=["pizza","burger","chocolate"]
cost=[12,20,30]
while True:
    
    option=input()
    match option:
        case "order":
            print(it)
            item=input()
            if item in it:
                q=int(input("q:"))
                i=it.index(item)
                bill=q*cost[i]
            else:
                print("item not exist")
        case "exit":
            print("exit")
            break
        case _:
            print("invalid")
print("total bill",bill)
