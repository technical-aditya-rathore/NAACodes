import numpy as np


def gauss_jordan(a, b):
    n = len(b)
    aug = np.hstack([a, b.reshape(-1, 1)])

    for i in range(n):
        # Pivoting: swap if diagonal element is zero
        if aug[i][i] == 0:
            for k in range(i+1, n):
                if aug[k][i] != 0:
                    aug[[i, k]] = aug[[k, i]]
                    break

        # Make pivot = 1
        aug[i] = aug[i] / aug[i][i]

        # Eliminate other rows
        for j in range(n):
            if i != j:
                aug[j] -= aug[j][i] * aug[i]

    return aug[:, -1]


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

print("\nSolution using Gauss-Jordan:")
print(gauss_jordan(a, b))
