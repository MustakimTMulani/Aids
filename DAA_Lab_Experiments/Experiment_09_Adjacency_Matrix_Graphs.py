"""
DY PATIL INTERNATIONAL UNIVERSITY – MCA I SEMESTER
Design Analysis & Algorithm Lab (MCA1002P)
Adjacency Matrix Representation of Directed and Undirected Graphs

AIM: To represent directed and undirected graphs using adjacency matrices, calculate vertex degrees, and check whether a specified edge is present.

SOFTWARE / HARDWARE TOOLS:
Software: Python 3.x and an IDE such as IDLE, VS Code, PyCharm, or Jupyter Notebook.
Operating System: Windows 10/11 or Ubuntu Linux.
Hardware: Desktop or laptop with Intel Core i3 equivalent processor and 4 GB RAM.

PROCEDURE:
1. Create an n x n matrix initialised with zeros.
2. For each edge, set matrix[u][v] to 1; for an undirected graph, also set matrix[v][u] to 1.
3. Display the adjacency matrix.
4. For an undirected graph, calculate each vertex degree by summing its row.
5. For a directed graph, calculate out-degree from the row sum and in-degree from the column sum.
6. Check an edge by examining the corresponding matrix entry.

RESULT: The undirected graph has vertex degrees 2, 2, 3, and 1. Directed in-degrees and out-degrees are calculated correctly. Edge 2->1 is present in the undirected graph and absent in the directed graph.

EXPECTED OUTPUT:
UNDIRECTED GRAPH
Degree of node 0 = 2
Degree of node 1 = 2
Degree of node 2 = 3
Degree of node 3 = 1
DIRECTED GRAPH
Node 0: In-degree = 0, Out-degree = 2
Node 1: In-degree = 1, Out-degree = 1
Node 2: In-degree = 2, Out-degree = 1
Node 3: In-degree = 1, Out-degree = 0
Edge 2->1 in undirected graph: Present
Edge 2->1 in directed graph  : Not present

OUTCOME: Represented directed and undirected graphs using adjacency matrices, calculated vertex degrees, and performed O(1) edge lookups.
"""
# Experiment 9: Adjacency Matrix Representation of Directed and Undirected Graphs

def create_matrix(n, edges, directed):
    matrix = [[0] * n for _ in range(n)]

    for u, v in edges:
        matrix[u][v] = 1
        if not directed:
            matrix[v][u] = 1

    return matrix


def print_matrix(matrix):
    n = len(matrix)
    print("     " + "  ".join(str(i) for i in range(n)))

    for i in range(n):
        print(f"  {i}  " + "  ".join(str(x) for x in matrix[i]))


def edge_present(matrix, u, v):
    return matrix[u][v] == 1


n = 4
edges = [(0, 1), (0, 2), (1, 2), (2, 3)]

# ----- Undirected graph -----
print("UNDIRECTED GRAPH")
und = create_matrix(n, edges, directed=False)
print_matrix(und)

for i in range(n):
    print(f"  Degree of node {i} = {sum(und[i])}")

# ----- Directed graph -----
print("\nDIRECTED GRAPH")
dirg = create_matrix(n, edges, directed=True)
print_matrix(dirg)

for i in range(n):
    out_deg = sum(dirg[i])
    in_deg = sum(dirg[j][i] for j in range(n))
    print(f"  Node {i}: In-degree = {in_deg}, Out-degree = {out_deg}")

# ----- Edge check -----
print("\nEDGE CHECK")
for u, v in [(1, 2), (2, 1), (0, 3)]:
    print(f"  Edge {u}->{v} in undirected graph: "
          f"{'Present' if edge_present(und, u, v) else 'Not present'}")
    print(f"  Edge {u}->{v} in directed graph  : "
          f"{'Present' if edge_present(dirg, u, v) else 'Not present'}")
