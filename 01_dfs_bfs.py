# Problem Statement:
# Implement Depth First Search (DFS) and Breadth First Search (BFS)
# using an undirected graph.

from collections import defaultdict, deque

graph = defaultdict(list)

def add_edge(u, v):
    graph[u].append(v)
    graph[v].append(u)

def dfs(node, visited):
    visited.add(node)
    print(node, end=" ")

    for neighbor in graph[node]:
        if neighbor not in visited:
            dfs(neighbor, visited)

def bfs(start):
    visited = set()
    queue = deque([start])

    visited.add(start)

    while queue:
        node = queue.popleft()
        print(node, end=" ")

        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)

add_edge(0,1)
add_edge(0,2)
add_edge(1,3)
add_edge(2,4)

print("DFS Traversal:")
dfs(0, set())

print("\nBFS Traversal:")
bfs(0)
