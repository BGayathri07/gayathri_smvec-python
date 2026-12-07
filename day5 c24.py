n=4
for i in range(4):
    for j in range(4):
        if i==0 or j==n-1 or j==0 or i==n-1:
            print("*",end=" ")
        else:
            print(" ",end=" ")
    
