def has_cycle(graph):
    visited = [False] * len(graph)
    for start in range(len(graph)):
        if visited[start]:
            continue

        visited[start] = True
        stack = [(start, -1)]
        while stack:
            vertex, parent = stack.pop()
            for neighbor in graph[vertex]:
                if neighbor == parent:
                    continue
                if visited[neighbor]:
                    return True
                visited[neighbor] = True
                stack.append((neighbor, vertex))

    return False


print(has_cycle([[1], [0, 2], [1]]))
print(has_cycle([[1, 2], [0, 2], [0, 1]]))
