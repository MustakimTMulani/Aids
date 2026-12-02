"""
DY PATIL INTERNATIONAL UNIVERSITY – MCA I SEMESTER
Design Analysis & Algorithm Lab (MCA1002P)
Implementation of Linear Algorithms

AIM: To implement Linear Search, find the largest number in a list, and calculate the sum of all elements, and analyse their time complexity.

SOFTWARE / HARDWARE TOOLS:
Software: Python 3.x and an IDE such as IDLE, VS Code, PyCharm, or Jupyter Notebook.
Operating System: Windows 10/11 or Ubuntu Linux.
Hardware: Desktop or laptop with Intel Core i3 equivalent processor and 4 GB RAM.

PROCEDURE:
1. Create a Python file and define functions for Linear Search, finding the largest element, and finding the sum.
2. Traverse the list sequentially in Linear Search and return the index when the key is found; otherwise return -1.
3. Initialise the largest value with the first element and compare it with the remaining elements.
4. Initialise total to zero and add every list element to it.
5. Call the functions using sample inputs, execute the program, and verify the output.

RESULT: Linear Search finds 23 at index 2 and reports 50 as not found. The largest element is 62 and the sum is 177.

EXPECTED OUTPUT:
List: [34, 7, 23, 32, 5, 62, 14]
Element 23 found at index 2
Element 50 not found
Largest element: 62
Sum of elements: 177

OUTCOME: Implemented simple linear-time algorithms and understood that each requires O(n) time and O(1) extra space.
"""
# Experiment 1: Linear Search, Largest Number and Sum of a List

def linear_search(arr, key):
    """Return the index of key in arr, or -1 if not found."""
    for i in range(len(arr)):
        if arr[i] == key:
            return i
    return -1


def find_largest(arr):
    """Return the largest element of arr."""
    if not arr:
        raise ValueError("List must not be empty")
    largest = arr[0]
    for x in arr[1:]:
        if x > largest:
            largest = x
    return largest


def find_sum(arr):
    """Return the sum of all elements of arr."""
    total = 0
    for x in arr:
        total += x
    return total


data = [34, 7, 23, 32, 5, 62, 14]
print("List:", data)

key = 23
pos = linear_search(data, key)
if pos != -1:
    print(f"Element {key} found at index {pos}")
else:
    print(f"Element {key} not found")

key = 50
pos = linear_search(data, key)
if pos != -1:
    print(f"Element {key} found at index {pos}")
else:
    print(f"Element {key} not found")

print("Largest element:", find_largest(data))
print("Sum of elements:", find_sum(data))
