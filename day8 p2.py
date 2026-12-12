n = int(input("Enter the size:"))
a = []

for i in range(n):
    value = int(input("Enter the value:"))
    a.append(value)

unique = []

for i in a:
    if i not in unique:
        unique.append(i)

unique.sort()

if len(unique) >= 2:
    print("Second Largest Unique Number:", unique[-2])
else:
    print("Second largest number does not exist")
