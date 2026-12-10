# 11_graph_bfs_dfs.py
# Topic: DSA - Graph traversal: BFS and DFS
# This program stores a graph as an adjacency dictionary and
# walks it two ways: breadth-first (level by level, with a queue)
# and depth-first (as deep as possible first, with recursion).

from collections import deque


def bfs(graph, start):
    """Breadth-first walk: visit neighbours before going deeper."""
    visited = [start]
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbour in graph[node]:
            if neighbour not in visited:
                visited.append(neighbour)
                queue.append(neighbour)
    return visited


def dfs(graph, start, visited=None):
    """Depth-first walk: follow one path to the end, then backtrack."""
    if visited is None:
        visited = []
    visited.append(start)
    for neighbour in graph[start]:
        if neighbour not in visited:
            dfs(graph, neighbour, visited)
    return visited


graph = {  # change this graph to try your own input
    "A": ["B", "C"],
    "B": ["D", "E"],
    "C": ["F"],
    "D": [],
    "E": ["F"],
    "F": [],
}

print("Graph:", graph)
print("BFS from A:", bfs(graph, "A"))
print("DFS from A:", dfs(graph, "A"))

# Sample run:
#   $ python3 11_graph_bfs_dfs.py
#   Output:
#   Graph: {'A': ['B', 'C'], 'B': ['D', 'E'], 'C': ['F'], 'D': [], 'E': ['F'], 'F': []}
#   BFS from A: ['A', 'B', 'C', 'D', 'E', 'F']
#   DFS from A: ['A', 'B', 'D', 'E', 'F', 'C']
