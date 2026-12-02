"""
DY PATIL INTERNATIONAL UNIVERSITY – MCA I SEMESTER
Design Analysis & Algorithm Lab (MCA1002P)
8-Queens Problem Using Backtracking

AIM: To solve the 8-Queens problem using Backtracking, display a valid board configuration, and count all solutions.

SOFTWARE / HARDWARE TOOLS:
Software: Python 3.x and an IDE such as IDLE, VS Code, PyCharm, or Jupyter Notebook.
Operating System: Windows 10/11 or Ubuntu Linux.
Hardware: Desktop or laptop with Intel Core i3 equivalent processor and 4 GB RAM.

PROCEDURE:
1. Represent the board using a one-dimensional list in which each row stores the column of its queen.
2. Define a safety function to check columns and diagonals.
3. Place a queen in a safe column and recursively process the next row.
4. If no safe position is available, backtrack and try another column.
5. Count all complete arrangements and display the first valid solution.

RESULT: The program displays a valid eight-queen arrangement and finds 92 distinct solutions.

EXPECTED OUTPUT:
First solution of the 8-Queens problem:
Q . . . . . . .
. . . . Q . . .
. . . . . . . Q
. . . . . Q . .
. . Q . . . . .
. . . . . . Q .
. Q . . . . . .
. . . Q . . . .
Total number of solutions = 92

OUTCOME: Used Backtracking to explore valid arrangements and reject positions that violate the queen constraints.
"""
# Experiment 6: 8-Queens Problem using Backtracking

N = 8
solutions = 0
first_solution = None


def is_safe(board, row, col):
    """Check whether a queen can be placed at board[row][col]."""
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True


def solve(board, row):
    global solutions, first_solution

    if row == N:
        solutions += 1
        if first_solution is None:
            first_solution = board[:]
        return

    for col in range(N):
        if is_safe(board, row, col):
            board[row] = col
            solve(board, row + 1)
            board[row] = -1


board = [-1] * N
solve(board, 0)

print("First solution of the 8-Queens problem:")
for r in range(N):
    print("  " + " ".join(
        "Q" if first_solution[r] == c else "." for c in range(N)
    ))

print("Queen positions (row, column):",
      [(r + 1, first_solution[r] + 1) for r in range(N)])
print("Total number of solutions =", solutions)
