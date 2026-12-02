"""
DY PATIL INTERNATIONAL UNIVERSITY – MCA I SEMESTER
Design Analysis & Algorithm Lab (MCA1002P)
Knapsack and Graph Coloring

AIM: To implement the 0/1 Knapsack problem using Dynamic Programming and the m-Coloring problem using Backtracking in Python.

SOFTWARE / HARDWARE TOOLS:
Software: Python 3.x and an IDE such as IDLE, VS Code, PyCharm, or Jupyter Notebook.
Operating System: Windows 10/11 or Ubuntu Linux.
Hardware: Desktop or laptop with Intel Core i3 equivalent processor and 4 GB RAM.

PROCEDURE:
1. Create a Dynamic Programming table for the 0/1 Knapsack problem.
2. Fill the table using the choice between including and excluding each item.
3. Trace the table backwards to identify the selected items.
4. Represent the graph using an adjacency matrix.
5. Use a safety-checking function and recursive backtracking to assign colours to vertices.
6. Execute both programs with sample data and record the results.

RESULT: For capacity 50, Knapsack gives maximum value 220 by selecting items 2 and 3. The sample graph is coloured successfully using three colours.

EXPECTED OUTPUT:
Maximum value = 220
Items selected (1-based): [2, 3]
Graph can be colored with 3 colors:
Vertex 0 -> Color 1
Vertex 1 -> Color 2
Vertex 2 -> Color 3
Vertex 3 -> Color 2

OUTCOME: Applied Dynamic Programming to an optimization problem and Backtracking to a graph constraint problem.
"""
# Experiment 5: 0/1 Knapsack (Dynamic Programming) and Graph Coloring (Backtracking)

# ---------- Part A: 0/1 Knapsack ----------
def knapsack(W, wt, val, n):
    """Return maximum value and selected items for capacity W."""
    K = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if wt[i - 1] <= w:
                K[i][w] = max(
                    val[i - 1] + K[i - 1][w - wt[i - 1]],
                    K[i - 1][w]
                )
            else:
                K[i][w] = K[i - 1][w]

    # Trace back the selected items.
    items = []
    w = W
    for i in range(n, 0, -1):
        if K[i][w] != K[i - 1][w]:
            items.append(i)
            w -= wt[i - 1]

    return K[n][W], sorted(items)


# ---------- Part B: Graph Coloring ----------
def is_safe(v, graph, color, c):
    for u in range(len(graph)):
        if graph[v][u] == 1 and color[u] == c:
            return False
    return True


def graph_coloring(graph, m, color, v):
    if v == len(graph):
        return True

    for c in range(1, m + 1):
        if is_safe(v, graph, color, c):
            color[v] = c
            if graph_coloring(graph, m, color, v + 1):
                return True
            color[v] = 0

    return False


print("---- 0/1 Knapsack Problem ----")
val = [60, 100, 120]
wt = [10, 20, 30]
W = 50

print("Values  :", val)
print("Weights :", wt)
print("Capacity:", W)

best, chosen = knapsack(W, wt, val, len(val))
print("Maximum value =", best)
print("Items selected (1-based):", chosen)

print("\n---- Graph Coloring Problem ----")
graph = [[0, 1, 1, 1],
         [1, 0, 1, 0],
         [1, 1, 0, 1],
         [1, 0, 1, 0]]

m = 3
color = [0] * len(graph)

if graph_coloring(graph, m, color, 0):
    print(f"Graph can be colored with {m} colors:")
    for v, c in enumerate(color):
        print(f"  Vertex {v} -> Color {c}")
else:
    print(f"Graph cannot be colored with {m} colors")
