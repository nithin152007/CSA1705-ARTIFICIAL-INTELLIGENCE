graph = {
    1: [2, 3],
    2: [1, 5, 6],
    3: [1, 7, 4],
    4: [3, 8],
    5: [2],
    6: [2],
    7: [3, 8],
    8: [7, 4]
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

    print("BFS:", end=" ")
    for i in range(len(visited)):
        print(visited[i], end="")
        if i < len(visited) - 1:
            print(" -> ", end="")
    print()


# DFS
def dfs(node, visited):
    if node not in visited:
        visited.append(node)

        for n in graph[node]:
            dfs(n, visited)


bfs(1)

visited = []
dfs(1, visited)

print("DFS:", end=" ")
for i in range(len(visited)):
    print(visited[i], end="")
    if i < len(visited) - 1:
        print(" -> ", end="")
print()
