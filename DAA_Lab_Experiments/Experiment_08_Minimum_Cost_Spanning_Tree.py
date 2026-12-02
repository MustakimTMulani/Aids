"""
DY PATIL INTERNATIONAL UNIVERSITY – MCA I SEMESTER
Design Analysis & Algorithm Lab (MCA1002P)
Minimum Cost Spanning Tree

AIM: To implement Kruskal's and Prim's algorithms to find the Minimum Cost Spanning Tree of a connected, weighted, undirected graph.

SOFTWARE / HARDWARE TOOLS:
Software: Python 3.x and an IDE such as IDLE, VS Code, PyCharm, or Jupyter Notebook.
Operating System: Windows 10/11 or Ubuntu Linux.
Hardware: Desktop or laptop with Intel Core i3 equivalent processor and 4 GB RAM.

PROCEDURE:
1. Represent the graph as a list of weighted edges and an adjacency matrix.
2. Sort the edges by weight for Kruskal's algorithm.
3. Use Disjoint Set Union to avoid adding edges that create cycles.
4. For Prim's algorithm, start from a vertex and repeatedly add the minimum-weight edge connecting a new vertex.
5. Print the MST edges and total cost for both algorithms and compare their costs.

RESULT: Both Kruskal's and Prim's algorithms find an MST with total cost 16.

EXPECTED OUTPUT:
Kruskal's MST edges:
0 - 1 : 2
1 - 2 : 3
1 - 4 : 5
0 - 3 : 6
Total cost = 16
Prim's MST total cost = 16

OUTCOME: Implemented two Greedy algorithms for MST. Kruskal's complexity is O(E log E), while the adjacency-matrix implementation of Prim's algorithm is O(V^2).
"""
# Experiment 8: Minimum Cost Spanning Tree (Kruskal's and Prim's Algorithms)

# ---------- Kruskal's algorithm using Disjoint Set Union ----------
def find(parent, i):
    if parent[i] != i:
        parent[i] = find(parent, parent[i])
    return parent[i]


def union(parent, rank, x, y):
    rx, ry = find(parent, x), find(parent, y)

    if rank[rx] < rank[ry]:
        parent[rx] = ry
    elif rank[rx] > rank[ry]:
        parent[ry] = rx
    else:
        parent[ry] = rx
        rank[rx] += 1


def kruskal(n, edges):
    edges = sorted(edges, key=lambda e: e[2])
    parent = list(range(n))
    rank = [0] * n
    mst, cost = [], 0

    for u, v, w in edges:
        if find(parent, u) != find(parent, v):
            union(parent, rank, u, v)
            mst.append((u, v, w))
            cost += w
            if len(mst) == n - 1:
                break

    return mst, cost


# ---------- Prim's algorithm using adjacency matrix ----------
def prim(graph):
    n = len(graph)
    INF = float('inf')
    key = [INF] * n
    parent = [-1] * n
    in_mst = [False] * n
    key[0] = 0

    for _ in range(n):
        u = min(
            (k, i) for i, k in enumerate(key) if not in_mst[i]
        )[1]
        in_mst[u] = True

        for v in range(n):
            if graph[u][v] and not in_mst[v] and graph[u][v] < key[v]:
                key[v] = graph[u][v]
                parent[v] = u

    mst = [(parent[v], v, graph[parent[v]][v]) for v in range(1, n)]
    return mst, sum(w for _, _, w in mst)


n = 5
edges = [(0, 1, 2), (0, 3, 6), (1, 2, 3), (1, 3, 8),
         (1, 4, 5), (2, 4, 7), (3, 4, 9)]

graph = [[0] * n for _ in range(n)]
for u, v, w in edges:
    graph[u][v] = graph[v][u] = w

print("Edges (u, v, weight):", edges)

mst, cost = kruskal(n, edges)
print("\nKruskal's MST edges:")
for u, v, w in mst:
    print(f"  {u} - {v} : {w}")
print("Total cost =", cost)

mst, cost = prim(graph)
print("\nPrim's MST edges:")
for u, v, w in mst:
    print(f"  {u} - {v} : {w}")
print("Total cost =", cost)
