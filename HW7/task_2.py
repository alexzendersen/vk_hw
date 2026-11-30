def is_tree(graph):
    if not graph:
        return False

    neighbor_count = sum(len(neighbors) for neighbors in graph)
    if neighbor_count != 2 * (len(graph) - 1):
        return False

    visited = {0}
    stack = [0]
    while stack:
        vertex = stack.pop()
        for neighbor in graph[vertex]:
            if neighbor not in visited:
                visited.add(neighbor)
                stack.append(neighbor)

    return len(visited) == len(graph)


print(is_tree([[1, 2], [0], [0]]))
print(is_tree([[1, 2], [0, 2], [0, 1], []]))
print(is_tree([[]]))
