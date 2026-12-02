"""
DY PATIL INTERNATIONAL UNIVERSITY – MCA I SEMESTER
Design Analysis & Algorithm Lab (MCA1002P)
Strassen's Matrix Multiplication

AIM: To implement Strassen's matrix multiplication algorithm using Divide and Conquer and verify the product of two square matrices.

SOFTWARE / HARDWARE TOOLS:
Software: Python 3.x and an IDE such as IDLE, VS Code, PyCharm, or Jupyter Notebook.
Operating System: Windows 10/11 or Ubuntu Linux.
Hardware: Desktop or laptop with Intel Core i3 equivalent processor and 4 GB RAM.

PROCEDURE:
1. Define matrix addition, subtraction, and splitting functions.
2. Divide each input matrix into four equal quadrants.
3. Recursively calculate the seven intermediate products used by Strassen's method.
4. Combine the seven products to obtain the four quadrants of the result matrix.
5. Execute the program using two 4 x 4 matrices and verify the product.

RESULT: Strassen's algorithm produces the matrix product shown below, matching conventional matrix multiplication.

EXPECTED OUTPUT:
Product C = A x B (Strassen):
[14, 13, 5, 9]
[34, 29, 17, 25]
[54, 45, 29, 41]
[74, 61, 41, 57]

OUTCOME: Implemented Strassen's algorithm, which uses seven recursive multiplications and has time complexity approximately O(n^2.81).
"""
# Experiment 4: Strassen's Matrix Multiplication (Divide and Conquer)

def add(A, B):
    n = len(A)
    return [[A[i][j] + B[i][j] for j in range(n)] for i in range(n)]


def sub(A, B):
    n = len(A)
    return [[A[i][j] - B[i][j] for j in range(n)] for i in range(n)]


def split(M):
    """Split matrix M into four equal quadrants."""
    n = len(M) // 2
    A11 = [row[:n] for row in M[:n]]
    A12 = [row[n:] for row in M[:n]]
    A21 = [row[:n] for row in M[n:]]
    A22 = [row[n:] for row in M[n:]]
    return A11, A12, A21, A22


def strassen(A, B):
    """Multiply square matrices A and B (size a power of 2)."""
    n = len(A)

    if n == 1:
        return [[A[0][0] * B[0][0]]]

    A11, A12, A21, A22 = split(A)
    B11, B12, B21, B22 = split(B)

    M1 = strassen(add(A11, A22), add(B11, B22))
    M2 = strassen(add(A21, A22), B11)
    M3 = strassen(A11, sub(B12, B22))
    M4 = strassen(A22, sub(B21, B11))
    M5 = strassen(add(A11, A12), B22)
    M6 = strassen(sub(A21, A11), add(B11, B12))
    M7 = strassen(sub(A12, A22), add(B21, B22))

    C11 = add(sub(add(M1, M4), M5), M7)
    C12 = add(M3, M5)
    C21 = add(M2, M4)
    C22 = add(sub(add(M1, M3), M2), M6)

    half = n // 2
    C = [[0] * n for _ in range(n)]

    for i in range(half):
        for j in range(half):
            C[i][j] = C11[i][j]
            C[i][j + half] = C12[i][j]
            C[i + half][j] = C21[i][j]
            C[i + half][j + half] = C22[i][j]

    return C


def print_matrix(name, M):
    print(name)
    for row in M:
        print("  ", row)


A = [[1, 2, 3, 4],
     [5, 6, 7, 8],
     [9, 10, 11, 12],
     [13, 14, 15, 16]]

B = [[1, 0, 2, 1],
     [0, 1, 0, 2],
     [3, 1, 1, 0],
     [1, 2, 0, 1]]

print_matrix("Matrix A:", A)
print_matrix("Matrix B:", B)

C = strassen(A, B)
print_matrix("Product C = A x B (Strassen):", C)
