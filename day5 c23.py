space=0
for i in range(5):
    entry=input()
    if entry=="yes":
        
        space++
    elif entry=="exits":
        
        space--
    elif entry==50:
        print("parking fulll")
        break
    else:
        print("invalid")
    
