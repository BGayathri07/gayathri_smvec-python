n=int(input("enter no of elements:"))
list=[]
for i in range(n):
    a=int(input())
    list.append(a)
largest=max(list)
print("largest:",largest)
count=0
for i in range(n):
    
    if list[i]==largest:
        count+=1
        print("index",i)

print("occurence:",count)


        
    
