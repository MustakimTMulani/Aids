"""
DY PATIL INTERNATIONAL UNIVERSITY – MCA I SEMESTER
Design Analysis & Algorithm Lab (MCA1002P)
Traveling Salesperson Problem Using Dynamic Programming

AIM: To implement the Traveling Salesperson Problem using the Held-Karp Dynamic Programming method and find the minimum-cost tour.

SOFTWARE / HARDWARE TOOLS:
Software: Python 3.x and an IDE such as IDLE, VS Code, PyCharm, or Jupyter Notebook.
Operating System: Windows 10/11 or Ubuntu Linux.
Hardware: Desktop or laptop with Intel Core i3 equivalent processor and 4 GB RAM.

PROCEDURE:
1. Represent the cities and distances using a cost matrix.
2. Use a bitmask to represent the set of visited cities.
3. Create a DP table storing the minimum cost to reach each city for each visited-city set.
4. Update the table by extending paths to unvisited cities and store parent information.
5. Find the minimum cost of returning to the starting city and reconstruct the optimal tour.
6. Run the program using the sample four-city distance matrix.

RESULT: The optimal tour is 1 -> 3 -> 4 -> 2 -> 1, with a minimum cost of 80.

EXPECTED OUTPUT:
Optimal tour: 1 -> 3 -> 4 -> 2 -> 1
Minimum tour cost = 80

OUTCOME: Modelled TSP using Dynamic Programming and bitmasking. The time complexity is O(n^2 * 2^n).
"""
# Experiment 7: Traveling Salesperson Problem using Dynamic Programming
# Held-Karp algorithm with bitmasking

INF = float('inf')


def tsp(dist):
    n = len(dist)

    # dp[mask][i] = minimum cost to start at city 0,
    # visit all cities in mask, and finish at city i.
    dp = [[INF] * n for _ in range(1 << n)]
    parent = [[-1] * n for _ in range(1 << n)]
    dp[1][0] = 0

    for mask in range(1 << n):
        for i in range(n):
            if dp[mask][i] == INF or not (mask & (1 << i)):
                continue

            for j in range(n):
                if mask & (1 << j):
                    continue

                new_mask = mask | (1 << j)
                cost = dp[mask][i] + dist[i][j]

                if cost < dp[new_mask][j]:
                    dp[new_mask][j] = cost
                    parent[new_mask][j] = i

    full = (1 << n) - 1
    best, last = INF, -1

    for i in range(1, n):
        cost = dp[full][i] + dist[i][0]
        if cost < best:
            best, last = cost, i

    # Reconstruct the optimal tour.
    path = []
    mask = full

    while last != -1:
        path.append(last)
        prev = parent[mask][last]
        mask ^= (1 << last)
        last = prev

    path.reverse()
    path.append(0)
    return best, path


dist = [[0, 10, 15, 20],
        [10, 0, 35, 25],
        [15, 35, 0, 30],
        [20, 25, 30, 0]]

print("Distance matrix:")
for row in dist:
    print("  ", row)

cost, tour = tsp(dist)
print("Optimal tour:", " -> ".join(str(city + 1) for city in tour))
print("Minimum tour cost =", cost)
