a = []
a1 = int(input("Enter size of first list: "))

b = []
b1 = int(input("Enter size of second list: "))

new = []

for i in range(a1):
    v = int(input())
    a.append(v)

for i in range(b1):
    v1 = int(input())
    b.append(v1)

for i in a:
    for j in b:
        if i == j and i not in new:
            new.append(i)

if new:
    print("Common elements:", new)
else:
    print("No matching elements")

            
        
