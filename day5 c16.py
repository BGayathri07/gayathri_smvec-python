n=int(input("no of q:"))
count=0
ans=["delhi","10","20"]
for i in range(n):
    q=input("enter question:")
    a=input("enter ans:")
 
    if a == " ":
        print("invalid")
    
    elif a==ans[i]:
        count+=1
        mark=count*1
    else:
            print("inccrt")
print("final score:",mark)
p=(mark/n)*100
print("percent",p)
