
from collections import deque

# Graph Definition
graph = {
    'A': ['B', 'C'],
    'B': ['A', 'D', 'E'],
    'C': ['A', 'F'],
    'D': ['B'],
    'E': ['B', 'F'],
    'F': ['C', 'E']
}

# Breadth First Search (BFS) 
def bfs(graph, start, goal):
    visited = []
    queue = deque([[start]])

    while queue:
        path = queue.popleft()
        node = path[-1]

        if node not in visited:
            visited.append(node)
            print(f"  Visiting: {node}")

            if node == goal:
                return path

            for neighbour in graph[node]:
                new_path = list(path)
                new_path.append(neighbour)
                queue.append(new_path)

    return None

#  Depth First Search (DFS) ─
def dfs(graph, start, goal):
    visited = []
    stack = [[start]]

    while stack:
        path = stack.pop()
        node = path[-1]

        if node not in visited:
            visited.append(node)
            print(f"  Visiting: {node}")

            if node == goal:
                return path

            for neighbour in graph[node]:
                new_path = list(path)
                new_path.append(neighbour)
                stack.append(new_path)

    return None

# Run BFS 
print("=" * 45)
print("  BREADTH FIRST SEARCH (BFS)")
print("  Start: A  →  Goal: F")
print("=" * 45)
bfs_path = bfs(graph, 'A', 'F')
print(f"\n  BFS Path: {' → '.join(bfs_path)}")

# Run DFS 
print()
print("=" * 45)
print("  DEPTH FIRST SEARCH (DFS)")
print("  Start: A  →  Goal: F")
print("=" * 45)
dfs_path = dfs(graph, 'A', 'F')
print(f"\n  DFS Path: {' → '.join(dfs_path)}")

# Visualise Graph 
import matplotlib.pyplot as plt
import networkx as nx

G = nx.Graph(graph)
pos = nx.spring_layout(G, seed=42)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
fig.suptitle("BFS vs DFS - Path Visualisation", 
             fontsize=14, fontweight="bold")

# BFS plot
bfs_edges = [(bfs_path[i], bfs_path[i+1]) 
             for i in range(len(bfs_path)-1)]
nx.draw(G, pos, ax=ax1, with_labels=True,
        node_color="lightblue", node_size=1000,
        font_size=12, font_weight="bold")
nx.draw_networkx_edges(G, pos, edgelist=bfs_edges,
                       ax=ax1, edge_color="red",
                       width=3)
ax1.set_title(f"BFS Path: {' → '.join(bfs_path)}", 
              fontweight="bold")

# DFS plot
dfs_edges = [(dfs_path[i], dfs_path[i+1]) 
             for i in range(len(dfs_path)-1)]
nx.draw(G, pos, ax=ax2, with_labels=True,
        node_color="lightgreen", node_size=1000,
        font_size=12, font_weight="bold")
nx.draw_networkx_edges(G, pos, edgelist=dfs_edges,
                       ax=ax2, edge_color="red",
                       width=3)
ax2.set_title(f"DFS Path: {' → '.join(dfs_path)}", 
              fontweight="bold")

plt.tight_layout()
plt.savefig("search_paths.png", dpi=150)
plt.show()
print("\nSaved as search_paths.png")