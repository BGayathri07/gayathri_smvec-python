n=[0,1,0,0,1,1,1]
count_a=0
count_p=0
for i in n:
    if i==0:
        count_a+=1
    elif i==1:
        count_p+=1
    else:
        print("invalid")
print(count_a)
print(count_p)
