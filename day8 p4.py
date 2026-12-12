n = int(input("Enter the size:"))
a = []

for i in range(n):
    value = int(input("Enter the value:"))
    a.append(value)

k = 2

result = a[k:] + a[:k]

print("Original List:", a)
print("After Rotation:", result)
