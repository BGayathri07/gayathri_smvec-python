n=input()
b=n.split()
longest =b[0]
for i in b:
    if len(i)>len(longest):
        longest=i
print(longest)
    
