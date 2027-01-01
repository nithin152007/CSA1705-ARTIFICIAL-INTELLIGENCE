graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [],
    'E': [],
    'F': [],
    'G': []
}

# BFS
def bfs(start):
    visited = []
    queue = [start]

    while queue:
        node = queue.pop(0)

        if node not in visited:
            visited.append(node)

            for neighbour in graph[node]:
                if neighbour not in visited:
                    queue.append(neighbour)

    print(" -> ".join(visited))


# DFS
def dfs(node, visited):
    if node not in visited:
        visited.append(node)

        for neighbour in graph[node]:
            dfs(neighbour, visited)


print("BFS:")
bfs('A')

print("DFS:")
visited = []
dfs('A', visited)
print(" -> ".join(visited))
