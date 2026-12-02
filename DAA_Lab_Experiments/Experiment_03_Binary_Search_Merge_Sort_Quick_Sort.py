"""
DY PATIL INTERNATIONAL UNIVERSITY – MCA I SEMESTER
Design Analysis & Algorithm Lab (MCA1002P)
Binary Search, Merge Sort and Quick Sort

AIM: To implement Binary Search, Merge Sort, and Quick Sort using the Divide and Conquer strategy and compare their time complexities.

SOFTWARE / HARDWARE TOOLS:
Software: Python 3.x and an IDE such as IDLE, VS Code, PyCharm, or Jupyter Notebook.
Operating System: Windows 10/11 or Ubuntu Linux.
Hardware: Desktop or laptop with Intel Core i3 equivalent processor and 4 GB RAM.

PROCEDURE:
1. Create functions for recursive Binary Search, Merge Sort, merge, partition, and Quick Sort.
2. Divide the list into halves in Merge Sort, recursively sort them, and merge the sorted halves.
3. Choose a pivot and partition the list in Quick Sort, then recursively sort both partitions.
4. Apply Binary Search to a sorted list by repeatedly checking the middle element.
5. Execute the program and test both present and absent search keys.

RESULT: Merge Sort and Quick Sort both produce [3, 9, 10, 27, 38, 43, 82]. Binary Search finds 43 at index 5 and reports 15 as not found.

EXPECTED OUTPUT:
Original list      : [38, 27, 43, 3, 9, 82, 10]
After Merge Sort   : [3, 9, 10, 27, 38, 43, 82]
After Quick Sort   : [3, 9, 10, 27, 38, 43, 82]
Binary Search: 43 found at index 5
Binary Search: 15 not found

OUTCOME: Applied Divide and Conquer to searching and sorting. Binary Search takes O(log n), Merge Sort takes O(n log n), and Quick Sort takes O(n log n) on average and O(n^2) in the worst case.
"""
# Experiment 3: Binary Search, Merge Sort and Quick Sort (Divide and Conquer)

def binary_search(arr, low, high, key):
    """Recursive binary search on a sorted list."""
    if low > high:
        return -1

    mid = (low + high) // 2
    if arr[mid] == key:
        return mid
    elif key < arr[mid]:
        return binary_search(arr, low, mid - 1, key)
    else:
        return binary_search(arr, mid + 1, high, key)


def merge_sort(arr):
    """Sort arr using merge sort and return the sorted list."""
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)


def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result


def partition(arr, low, high):
    """Lomuto partition using the last element as pivot."""
    pivot = arr[high]
    i = low - 1

    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]

    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1


def quick_sort(arr, low, high):
    if low < high:
        p = partition(arr, low, high)
        quick_sort(arr, low, p - 1)
        quick_sort(arr, p + 1, high)


data = [38, 27, 43, 3, 9, 82, 10]
print("Original list      :", data)

sorted_ms = merge_sort(data)
print("After Merge Sort   :", sorted_ms)

qs = data[:]
quick_sort(qs, 0, len(qs) - 1)
print("After Quick Sort   :", qs)

key = 43
idx = binary_search(sorted_ms, 0, len(sorted_ms) - 1, key)
print(f"Binary Search: {key} found at index {idx}" if idx != -1
      else f"Binary Search: {key} not found")

key = 15
idx = binary_search(sorted_ms, 0, len(sorted_ms) - 1, key)
print(f"Binary Search: {key} found at index {idx}" if idx != -1
      else f"Binary Search: {key} not found")
