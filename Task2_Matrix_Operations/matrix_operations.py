
import numpy as np

print("===== MATRIX OPERATIONS TOOL =====")

# Read matrix size
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

# Read Matrix A
print("\nEnter Matrix A elements row by row:")
A = []

for i in range(rows):
    row = list(map(int, input().split()))
    A.append(row)

# Read Matrix B
print("\nEnter Matrix B elements row by row:")
B = []

for i in range(rows):
    row = list(map(int, input().split()))
    B.append(row)

# Convert lists into NumPy arrays
A = np.array(A)
B = np.array(B)

print("\nMatrix A:")
print(A)

print("\nMatrix B:")
print(B)

# Addition
print("\n1. Matrix Addition:")
print(np.add(A, B))

# Subtraction
print("\n2. Matrix Subtraction:")
print(np.subtract(A, B))

# Element-wise multiplication
print("\n3. Element-wise Multiplication:")
print(np.multiply(A, B))

# Matrix multiplication
print("\n4. Matrix Multiplication:")
print(np.matmul(A, B))

# Transpose
print("\n5. Transpose of Matrix A:")
print(np.transpose(A))

# Determinant
if rows == cols:
    print("\n6. Determinant of Matrix A:")
    print(np.linalg.det(A))
else:
    print("\nDeterminant requires a square matrix.")
