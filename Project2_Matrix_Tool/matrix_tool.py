# ==========================================
# Project 2 : Matrix Operations Tool
# Using NumPy
# ==========================================

import numpy as np

print("======================================")
print("      MATRIX OPERATIONS TOOL")
print("======================================")

# -----------------------------
# Input Matrix Size
# -----------------------------
rows = int(input("Enter number of rows: "))
cols = int(input("Enter number of columns: "))

# -----------------------------
# Input Matrix A
# -----------------------------
print("\nEnter values for Matrix A")

A = []

for i in range(rows):
    row = list(map(float, input(f"Enter row {i+1}: ").split()))
    A.append(row)

A = np.array(A)

# -----------------------------
# Input Matrix B
# -----------------------------
print("\nEnter values for Matrix B")

B = []

for i in range(rows):
    row = list(map(float, input(f"Enter row {i+1}: ").split()))
    B.append(row)

B = np.array(B)

# -----------------------------
# Display Matrices
# -----------------------------
print("\n========== MATRIX A ==========")
print(A)

print("\n========== MATRIX B ==========")
print(B)

# -----------------------------
# Addition
# -----------------------------
print("\n========== ADDITION ==========")
print(A + B)

# -----------------------------
# Subtraction
# -----------------------------
print("\n========== SUBTRACTION ==========")
print(A - B)

# -----------------------------
# Multiplication
# -----------------------------
print("\n========== MULTIPLICATION ==========")

if A.shape[1] == B.shape[0]:
    print(np.dot(A, B))
else:
    print("Matrix multiplication is not possible.")

# -----------------------------
# Transpose
# -----------------------------
print("\n========== TRANSPOSE OF MATRIX A ==========")
print(A.T)

print("\n========== TRANSPOSE OF MATRIX B ==========")
print(B.T)

# -----------------------------
# Determinant
# -----------------------------
print("\n========== DETERMINANT ==========")

if rows == cols:
    print("Determinant of Matrix A :", np.linalg.det(A))
    print("Determinant of Matrix B :", np.linalg.det(B))
else:
    print("Determinant can only be calculated for square matrices.")

print("\n======================================")
print("Project Completed Successfully!")
print("======================================")