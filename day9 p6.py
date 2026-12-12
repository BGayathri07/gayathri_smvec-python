n=[10,50,90,80,20,50]
largest=max(n)
second=0
for i in n:
    if i>second and i<largest:
        second=i
print(second)
