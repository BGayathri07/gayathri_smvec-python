item=["pizza","burger","chocolate","chips"]
cost=[50,60,10,5]
bill=0
while True:
    print("1.order")
    print("2.exit")
    print("3.invalid")
    option=int(input())
    if option==1:
        print(item)
        select=input("select item:")
        if select in item:
            i=item.index(select)
            quantity=int(input("quantity"))
            bill+=quantity*cost[i]
     
    elif option==2:
        print("exit")
        break
    else:
        print("invalid")
print("total bill:",bill)

    
