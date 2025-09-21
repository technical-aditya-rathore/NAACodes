import numpy as np


def gauss_elimination(a, b):
    n = len(b)
    # Forward elimination
    for i in range(n):
        for j in range(i+1, n):
            factor = a[j][i] / a[i][i]
            b[j] -= factor * b[i]
            a[j] -= factor * a[i]
    # Back substitution
    x = np.zeros(n)
    for i in range(n-1, -1, -1):
        x[i] = (b[i] - np.dot(a[i][i+1:], x[i+1:])) / a[i][i]
    return x


# Runtime input
n = int(input("Enter number of equations: "))
a = []
b = []

print("Enter coefficients row-wise (space separated):")
for i in range(n):
    row = list(map(float, input(f"Row {i+1}: ").split()))
    a.append(row)

print("Enter RHS values:")
for i in range(n):
    b.append(float(input(f"b[{i+1}]: ")))

a = np.array(a, float)
b = np.array(b, float)

print("\nSolution using Gauss Elimination:")
print(gauss_elimination(a, b))
