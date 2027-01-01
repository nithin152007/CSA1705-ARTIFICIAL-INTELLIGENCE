graph = {
    1: [2, 3],
    2: [1, 4, 5],
    3: [1],
    4: [2, 5],
    5: [2, 4]
}

# BFS
def bfs(start):
    visited = []
    queue = [start]

    while queue:
        node = queue.pop(0)

        if node not in visited:
            visited.append(node)

            for n in graph[node]:
                if n not in visited:
                    queue.append(n)

    print(" -> ".join(map(str, visited)))


# DFS
def dfs(node, visited):
    if node not in visited:
        visited.append(node)

        for n in graph[node]:
            dfs(n, visited)


print("BFS:")
bfs(1)

print("DFS:")
visited = []
dfs(1, visited)
print(" -> ".join(map(str, visited)))
