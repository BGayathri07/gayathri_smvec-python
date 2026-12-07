
n = 4

for i in range(n):
    for j in range(n):
        if j == 0 or j == 3 or i == 1:
            print("*", end=" ")
        else:
            print(" ", end=" ")
    print()
