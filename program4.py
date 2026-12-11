from math import comb

rows = int(input("Enter the number of rows: "))

for n in range(rows):
    for space in range(rows - n - 1):
        print(" ", end="")
    for k in range(n + 1):
        print(comb(n, k), end=" ")
    print()