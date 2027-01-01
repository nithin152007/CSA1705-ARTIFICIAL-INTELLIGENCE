graph = {
    1: [2, 7],
    2: [3, 6],
    3: [4, 5],
    4: [],
    5: [],
    6: [],
    7: [8, 10],
    8: [9],
    9: [],
    10: []
}

# BFS
def bfs(start):
    visited = []
    queue = [start]
    front = 0

    while front < len(queue):
        node = queue[front]
        front = front + 1

        if node not in visited:
            visited.append(node)

            for n in graph[node]:
                if n not in visited:
                    queue.append(n)

    print(" -> ".join(str(x) for x in visited))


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
print(" -> ".join(str(x) for x in visited))
