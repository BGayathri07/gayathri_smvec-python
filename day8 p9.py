marks=[
    [70,80,90],
    [85,75,80],
    [90,95,85]
]
high=0

for i in range(len(marks)):
    a=sum(marks[i])
    print("row" ,i+1,a)
    if i==0:
        high=a
        row=i+1
    if a > high:
        high=a
        row=i+1

        
print("highest row total",row)
        
    
