"""
DY PATIL INTERNATIONAL UNIVERSITY – MCA I SEMESTER
Design Analysis & Algorithm Lab (MCA1002P)
Tower of Hanoi

AIM: To write a recursive Python program for Tower of Hanoi, display every move, and verify the minimum number of moves is 2^n - 1.

SOFTWARE / HARDWARE TOOLS:
Software: Python 3.x and an IDE such as IDLE, VS Code, PyCharm, or Jupyter Notebook.
Operating System: Windows 10/11 or Ubuntu Linux.
Hardware: Desktop or laptop with Intel Core i3 equivalent processor and 4 GB RAM.

PROCEDURE:
1. Create a recursive function tower_of_hanoi(n, source, auxiliary, destination).
2. For one disk, move it directly from the source rod to the destination rod.
3. For more than one disk, move n-1 disks to the auxiliary rod, move the largest disk to the destination, and move the n-1 disks onto it.
4. Count and print each move.
5. Run the program for three disks and verify that seven moves are produced.

RESULT: The program produces the correct sequence of seven moves for three disks, matching 2^3 - 1.

EXPECTED OUTPUT:
Tower of Hanoi with 3 disks:
Move disk 1 from A to C
Move disk 2 from A to B
Move disk 1 from C to B
Move disk 3 from A to C
Move disk 1 from B to A
Move disk 2 from B to C
Move disk 1 from A to C
Total number of moves = 7 (2^3 - 1 = 7)

OUTCOME: Implemented recursion using base and recursive cases and observed the O(2^n) time complexity.
"""
# Experiment 2: Tower of Hanoi

moves = 0


def tower_of_hanoi(n, source, auxiliary, destination):
    """Move n disks from source to destination using auxiliary."""
    global moves

    if n <= 0:
        return

    if n == 1:
        moves += 1
        print(f"Move disk 1 from {source} to {destination}")
        return

    tower_of_hanoi(n - 1, source, destination, auxiliary)
    moves += 1
    print(f"Move disk {n} from {source} to {destination}")
    tower_of_hanoi(n - 1, auxiliary, source, destination)


n = 3
print(f"Tower of Hanoi with {n} disks:")
tower_of_hanoi(n, 'A', 'B', 'C')
print(f"Total number of moves = {moves} (2^{n} - 1 = {2**n - 1})")
