n=[5,10,5,20,5,30,10]
target=5
for i in range(len(n)):
    if n[i]==target:
        n.remove(target)
print(n)
