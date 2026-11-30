from collections import deque


def is_bipartite(graph):
    colors = [-1] * len(graph)
    for start in range(len(graph)):
        if colors[start] != -1:
            continue

        colors[start] = 0
        queue = deque([start])
        while queue:
            vertex = queue.popleft()
            for neighbor in graph[vertex]:
                if colors[neighbor] == -1:
                    colors[neighbor] = 1 - colors[vertex]
                    queue.append(neighbor)
                elif colors[neighbor] == colors[vertex]:
                    return False

    return True


print(is_bipartite([[1, 3], [0, 2], [1, 3], [0, 2]]))
print(is_bipartite([[], [2, 3], [1, 3], [1, 2]]))
